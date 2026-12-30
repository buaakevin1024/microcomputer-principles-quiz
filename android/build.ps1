#requires -Version 7
<#
.SYNOPSIS
    构建「微机原理刷题」离线 APK（原生 WebView + 命令行 Android SDK，无需 Gradle）。
.DESCRIPTION
    1. 调用上级目录的 build.py 从题库重新生成单文件 HTML，并复制为 assets/index.html；
    2. aapt2 编译/链接资源，javac 编译 Java，d8 生成 dex；
    3. 合并 dex、zipalign 对齐、apksigner 签名并校验；
    4. 将最终 APK 输出到上级目录的「微机原理刷题.apk」。
#>
param(
    [string]$SdkRoot = '',
    [string]$JdkHome = '',
    [switch]$SkipWebBuild
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$project = $PSScriptRoot
$webRoot = Split-Path $project -Parent

if (-not $SdkRoot) {
    if ($env:ANDROID_HOME) { $SdkRoot = $env:ANDROID_HOME }
    elseif ($env:ANDROID_SDK_ROOT) { $SdkRoot = $env:ANDROID_SDK_ROOT }
    else { throw '请设置 ANDROID_HOME（或 ANDROID_SDK_ROOT），或通过 -SdkRoot 指定 Android SDK 路径。' }
}
if (-not $JdkHome) {
    if ($env:JAVA_HOME) { $JdkHome = $env:JAVA_HOME }
    else { throw '请设置 JAVA_HOME，或通过 -JdkHome 指定 JDK 21 路径。' }
}

$buildTools = Join-Path $SdkRoot 'build-tools\35.0.0'
$aapt2 = Join-Path $buildTools 'aapt2.exe'
$zipalign = Join-Path $buildTools 'zipalign.exe'
$apksigner = Join-Path $buildTools 'apksigner.bat'
$d8 = Join-Path $buildTools 'd8.bat'
$androidJar = Join-Path $SdkRoot 'platforms\android-35\android.jar'
$javac = Join-Path $JdkHome 'bin\javac.exe'
$java = Join-Path $JdkHome 'bin\java.exe'

foreach ($required in @($aapt2, $zipalign, $apksigner, $d8, $androidJar, $javac, $java)) {
    if (-not (Test-Path -LiteralPath $required)) {
        throw "缺少构建工具：$required。请安装 Android SDK Platform 35 / Build-Tools 35.0.0，或通过 -SdkRoot / -JdkHome 指定路径。"
    }
}

$env:JAVA_HOME = $JdkHome
$env:PATH = (Join-Path $JdkHome 'bin') + [IO.Path]::PathSeparator + $env:PATH
$python = if ($env:PYTHON) { $env:PYTHON } else { (Get-Command python -ErrorAction Stop).Source }

if (-not $SkipWebBuild) {
    $buildPy = Join-Path $webRoot 'build.py'
    if (-not (Test-Path -LiteralPath $buildPy)) { throw "找不到网页构建脚本：$buildPy" }
    & $python -X utf8 $buildPy --from-json
    if ($LASTEXITCODE -ne 0) { throw "网页构建失败（build.py 退出码 $LASTEXITCODE）" }
}

$webHtml = Join-Path $webRoot '微机原理刷题.html'
if (-not (Test-Path -LiteralPath $webHtml)) { throw "找不到生成的网页：$webHtml" }

$assetsDir = Join-Path $project 'assets'
[IO.Directory]::CreateDirectory($assetsDir) | Out-Null
Copy-Item -LiteralPath $webHtml -Destination (Join-Path $assetsDir 'index.html') -Force

$buildDir = [IO.Path]::GetFullPath((Join-Path $project 'build'))
$expectedPrefix = [IO.Path]::GetFullPath($project + [IO.Path]::DirectorySeparatorChar)
if (-not $buildDir.StartsWith($expectedPrefix, [StringComparison]::OrdinalIgnoreCase)) {
    throw "拒绝清理非工程内目录：$buildDir"
}
if (Test-Path -LiteralPath $buildDir) {
    Remove-Item -LiteralPath $buildDir -Recurse -Force
}
foreach ($dir in @('gen', 'classes', 'dex', 'outputs')) {
    [IO.Directory]::CreateDirectory((Join-Path $buildDir $dir)) | Out-Null
}

$resZip = Join-Path $buildDir 'compiled-res.zip'
$genDir = Join-Path $buildDir 'gen'
$classesDir = Join-Path $buildDir 'classes'
$dexDir = Join-Path $buildDir 'dex'
$outDir = Join-Path $buildDir 'outputs'
$unsignedApk = Join-Path $outDir 'unsigned.apk'
$alignedApk = Join-Path $outDir 'aligned.apk'
$finalApk = Join-Path $outDir 'quiz-signed.apk'

Write-Host '[1/8] 编译 Android 资源...'
& $aapt2 compile --dir (Join-Path $project 'res') -o $resZip
if ($LASTEXITCODE -ne 0) { throw "aapt2 compile 失败（$LASTEXITCODE）" }

Write-Host '[2/8] 链接资源与清单...'
& $aapt2 link -o $unsignedApk -I $androidJar `
    --manifest (Join-Path $project 'AndroidManifest.xml') `
    --min-sdk-version 23 --target-sdk-version 34 `
    --java $genDir -A $assetsDir --auto-add-overlay $resZip
if ($LASTEXITCODE -ne 0) { throw "aapt2 link 失败（$LASTEXITCODE）" }

Write-Host '[3/8] 编译 Java 源码...'
$javaFiles = @(Get-ChildItem -LiteralPath (Join-Path $project 'src') -Recurse -Filter '*.java' -File |
    ForEach-Object FullName)
$javaFiles += @(Get-ChildItem -LiteralPath $genDir -Recurse -Filter '*.java' -File | ForEach-Object FullName)
& $javac -encoding UTF-8 -source 8 -target 8 -Xlint:-options -classpath $androidJar -d $classesDir @javaFiles
if ($LASTEXITCODE -ne 0) { throw "javac 失败（$LASTEXITCODE）" }

Write-Host '[4/8] 生成 classes.dex...'
$classFiles = @(Get-ChildItem -LiteralPath $classesDir -Recurse -Filter '*.class' -File | ForEach-Object FullName)
if ($classFiles.Count -eq 0) { throw 'javac 没有产生 class 文件' }
& $d8 --release --lib $androidJar --min-api 23 --output $dexDir @classFiles
if ($LASTEXITCODE -ne 0) { throw "d8 失败（$LASTEXITCODE）" }
& $python -X utf8 (Join-Path $project 'tools\add_entry.py') $unsignedApk (Join-Path $dexDir 'classes.dex') 'classes.dex'
if ($LASTEXITCODE -ne 0) { throw "写入 classes.dex 失败（$LASTEXITCODE）" }

Write-Host '[5/8] 4 字节对齐...'
& $zipalign -f -p 4 $unsignedApk $alignedApk
if ($LASTEXITCODE -ne 0) { throw "zipalign 失败（$LASTEXITCODE）" }

Write-Host '[6/8] 签名 APK...'
$keystoreDir = Join-Path $project 'keystore'
$propsPath = Join-Path $keystoreDir 'keystore.properties'
if (-not (Test-Path -LiteralPath $propsPath)) {
    # 仓库不含发布私钥。首次本地构建自动生成仅供测试的开发密钥，所在目录已被 .gitignore 忽略。
    $keytool = Join-Path $JdkHome 'bin\keytool.exe'
    if (-not (Test-Path -LiteralPath $keytool)) { throw "缺少 keytool：$keytool" }
    [IO.Directory]::CreateDirectory($keystoreDir) | Out-Null
    $devStore = Join-Path $keystoreDir 'local-debug.p12'
    $devPass = 'android'
    Write-Host '[提示] 未找到 keystore/keystore.properties，生成本地开发密钥（请勿用于正式发布）...'
    & $keytool -genkeypair -keystore $devStore -storetype PKCS12 -alias quiz-debug `
        -keyalg RSA -keysize 2048 -validity 10000 `
        -dname 'CN=Quiz Debug,O=Local Development,C=CN' `
        -storepass $devPass -keypass $devPass -noprompt
    if ($LASTEXITCODE -ne 0) { throw "生成本地开发密钥失败（$LASTEXITCODE）" }
    @(
        'storeFile=local-debug.p12'
        'keyAlias=quiz-debug'
        "storePassword=$devPass"
        "keyPassword=$devPass"
    ) | Set-Content -LiteralPath $propsPath -Encoding UTF8
}
$props = @{}
foreach ($line in (Get-Content -LiteralPath $propsPath -Encoding UTF8)) {
    $trimmed = $line.Trim()
    if (-not $trimmed -or $trimmed.StartsWith('#') -or $trimmed.StartsWith('!')) { continue }
    $eq = $trimmed.IndexOf('=')
    if ($eq -lt 1) { throw "keystore.properties 格式错误：$line" }
    $props[$trimmed.Substring(0, $eq).Trim()] = $trimmed.Substring($eq + 1).Trim()
}
foreach ($key in @('storeFile', 'keyAlias', 'storePassword', 'keyPassword')) {
    if (-not $props.ContainsKey($key) -or [string]::IsNullOrEmpty($props[$key])) {
        throw "keystore.properties 缺少 $key"
    }
}
$storePath = Join-Path $keystoreDir $props['storeFile']
if (-not (Test-Path -LiteralPath $storePath)) { throw "找不到签名密钥库：$storePath" }

$env:QUIZ_STORE_PASSWORD = $props['storePassword']
$env:QUIZ_KEY_PASSWORD = $props['keyPassword']
try {
    & $apksigner sign --ks $storePath --ks-key-alias $props['keyAlias'] `
        --ks-pass env:QUIZ_STORE_PASSWORD --key-pass env:QUIZ_KEY_PASSWORD --ks-type PKCS12 `
        --min-sdk-version 23 --v1-signing-enabled true --v2-signing-enabled true `
        --v3-signing-enabled true --v4-signing-enabled false --out $finalApk $alignedApk
    if ($LASTEXITCODE -ne 0) { throw "apksigner 签名失败（$LASTEXITCODE）" }
} finally {
    Remove-Item Env:QUIZ_STORE_PASSWORD -ErrorAction SilentlyContinue
    Remove-Item Env:QUIZ_KEY_PASSWORD -ErrorAction SilentlyContinue
}

Write-Host '[7/8] 校验签名与对齐...'
& $zipalign -c 4 $finalApk
if ($LASTEXITCODE -ne 0) { throw "zipalign 校验失败（$LASTEXITCODE）" }
& $apksigner verify --verbose --print-certs $finalApk
if ($LASTEXITCODE -ne 0) { throw "apksigner 校验失败（$LASTEXITCODE）" }

Write-Host '[8/8] 输出安装包...'
$rootApk = Join-Path $webRoot '微机原理刷题.apk'
Copy-Item -LiteralPath $finalApk -Destination $rootApk -Force
$info = Get-Item -LiteralPath $rootApk
$hash = (Get-FileHash -LiteralPath $rootApk -Algorithm SHA256).Hash
Write-Host "[OK] APK: $rootApk"
Write-Host ("[OK] 大小: {0:N0} 字节 ({1:N2} MB)" -f $info.Length, ($info.Length / 1MB))
Write-Host "[OK] SHA-256: $hash"
