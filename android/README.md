# 微机原理刷题 · 安卓离线版

这是刷题网页的原生 Android WebView 封装：只有一个 Activity，不依赖 Gradle、AndroidX 或第三方库。应用不申请任何权限、不访问网络；单文件网页与完整题库打包在 APK 的 `assets/index.html` 中，安装后即可离线打开。

## 目录结构

| 路径 | 说明 |
| --- | --- |
| `AndroidManifest.xml` | 应用清单：包名 `com.microcomp.quiz`，最低 Android 6.0（API 23），目标 API 34，声明零权限 |
| `src/com/microcomp/quiz/MainActivity.java` | WebView 容器、返回键处理、原生进度存储与剪贴板备份桥接 |
| `res/` | 应用名称、主题色、自适应图标与传统 PNG 图标 |
| `assets/index.html` | 由上级目录的网页成品复制而来，内联全部题目、样式和脚本 |
| `branding/` | 512×512 像素的应用图标源图 |
| `tools/` | 图标生成、DEX 写入等构建辅助脚本 |
| `build.ps1` | 一键构建、签名与校验脚本（PowerShell 7） |

## 构建环境

- PowerShell 7
- JDK 21（可通过 `JAVA_HOME` 或 `-JdkHome` 指定；需包含 `javac`、`java`、`keytool`）
- Android SDK：`platforms/android-35` 与 `build-tools/35.0.0`（可通过 `ANDROID_HOME` / `ANDROID_SDK_ROOT` 或 `-SdkRoot` 指定）
- Python 3（可通过 `PYTHON` 环境变量指定解释器）
- Pillow 仅在重新生成图标时需要，日常构建不依赖
- 不需要联网、不需要 Gradle，也不需要下载 AndroidX 依赖

## 一键构建

在 `android` 目录执行：

```powershell
pwsh -NoProfile -File .\build.ps1
```

或者先在仓库根目录设置环境变量：

```powershell
$env:ANDROID_HOME = 'C:\path\to\android-sdk'
$env:JAVA_HOME = 'C:\path\to\jdk-21'
pwsh -NoProfile -File .\android\build.ps1
```

脚本会依次：

1. 执行上级目录 `build.py --from-json`，从 `questions.json` 校验并重新生成 `微机原理刷题.html`，复制为 `assets/index.html`；
2. `aapt2 compile/link` 编译资源并生成 `R.java` 与基础 APK；
3. `javac` + `d8` 生成 `classes.dex` 并写入 APK；
4. `zipalign` 对齐，`apksigner` 使用 `keystore/quiz-release.p12`（或本地开发密钥）签名，启用 v1/v2/v3；
5. 校验签名与对齐，输出 `../微机原理刷题.apk`。

可选参数：`-SdkRoot <SDK路径>`、`-JdkHome <JDK路径>`、`-SkipWebBuild`（只使用现有网页 HTML，不重新生成）。中间产物在 `build/`，可安全删除。

> Windows 提示：若仓库位于包含中文的路径下，SDK 自带的 `aapt2.exe` 可能报 `failed to open directory`。请把仓库移动到纯英文路径后再构建；临时也可用 `subst Q: "你的仓库路径"` 映射一个英文盘符，在 `Q:\` 下运行脚本，构建完成后用 `subst Q: /D` 取消映射。

## 签名说明

- **公开发布的 APK** 使用项目维护者的私钥签名；私钥与口令不会提交到仓库。
- 若 `keystore/keystore.properties` 不存在，`build.ps1` 会自动生成一把本地开发密钥（`keystore/local-debug.p12`，别名 `quiz-debug`），仅用于本地测试。用该密钥构建的 APK 不能覆盖安装使用维护者密钥签名的版本。
- 正式发布可自行准备 PKCS12 密钥库，并在被 `.gitignore` 忽略的 `android/keystore/` 目录放入 `keystore.properties`：

```properties
storeFile=my-release.p12
keyAlias=my-alias
storePassword=你的密钥库口令
keyPassword=你的密钥口令
```

> 请妥善保管自己的密钥库；不要把密钥文件、口令或 `keystore.properties` 提交或上传。

## 重新生成图标（可选）

```powershell
python -X utf8 tools/generate_icons.py
```

需要 Pillow。`ic_launcher_foreground.xml` 是 Android 8.0+ 使用的矢量自适应图标；`generate_icons.py` 按同一套 108×108 坐标生成 Android 6.0–7.1 使用的各密度 PNG 及 `branding/ic_launcher_512.png`。

## 修改内容后升级

- 改题库：编辑上级目录的 `bank/*.py`，先运行 `python -X utf8 build.py` 校验并同步 `questions.json` 与网页，再运行 `build.ps1`。
- 改界面：编辑上级目录的 `template.html` 后重新运行 `build.ps1`。
- 升级应用版本：修改 `AndroidManifest.xml` 中的 `versionCode`、`versionName`，并使用原签名密钥才能覆盖安装并保留刷题记录。

## 兼容与行为说明

- 页面完全离线；Android 端禁用 WebView 网络加载，不申请网络、存储等权限。
- 返回键：先关闭题卡、搜索或设置等弹层，再回到首页；在首页再次按返回键才退出应用。
- 普通练习提前看解析后，该题按“已看答案”处理、不计入判分，可在结果页重练。模考按截止时间计时，返回首页后继续计时，交卷后可查看解析。
- 安卓端刷题进度通过 JavaScript Bridge 同步保存到原生 `SharedPreferences`（`quiz_state.xml`），进程被强制停止后仍保留；普通浏览器打开网页时使用 `localStorage`。设置页的“导出/导入”可用于跨设备迁移或手动留档。
- 深色模式跟随网页右上角按钮，并同步状态栏/导航栏颜色；不额外叠加系统强制深色，避免颜色错乱。
