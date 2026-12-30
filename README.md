# 微机原理 · 离线刷题

面向《微机原理与接口技术》课程复习的离线刷题应用：**单文件网页 + 原生 Android WebView APK**，内置 348 道题（318 道章节精编题 + 30 道 2025 年真题），不依赖网络、账号或后端服务。

![首页截图](docs/screenshot.png)

## 功能

- **348 题内置题库**：覆盖 8 个章节（信息表示、ARM Cortex-M、ARM 指令系统、汇编程序设计、存储器、总线、中断、I/O 接口），含单选题与判断题。
- **多种练习方式**：顺序练习、随机练习、易错专项、背题速记、章节勾选、关键词搜索、错题本、收藏夹。
- **模拟考试**：随机抽 30 道单选，限时 30 分钟；2025 年真题默认隐藏，可开启防剧透后按原题序模考。
- **学习反馈**：即时判分、课程解析、计算题步骤表格、SPI/I²C 等时序示意图；答题卡、进度统计、章节正确率。
- **体验细节**：深浅色主题、题目/解析放大、答对自动下一题、错题答对移出、随机打乱选项、仅刷未做题。
- **进度保存与迁移**：浏览器使用 `localStorage`；Android 端通过 JavaScript Bridge 同步写入原生 `SharedPreferences`，强制停止后仍保留。设置页可导出/导入 JSON 备份。
- **完全离线**：HTML 不包含外部脚本、样式、字体或图片请求；APK 不申请任何权限，并禁用 WebView 网络加载与非本地跳转。

## 直接使用

- **Android**：下载 [Releases](https://github.com/jk2981231640-sys/microcomputer-principles-quiz/releases/latest) 中的 APK，或使用仓库根目录的 `微机原理刷题.apk`。最低支持 Android 6.0（API 23）。
- **电脑浏览器**：直接用浏览器打开 `微机原理刷题.html`；Windows 下也可双击 `启动刷题小程序.bat`。
- **手机浏览器**：把 `微机原理刷题.html` 发送到手机后用浏览器打开即可，同样无需联网。

> 安装前请确认来源可信。更换签名后无法覆盖安装，升级前建议先在设置中导出进度备份。

## 项目结构

```text
.
├─ build.py                    # 题库校验 + 单文件 HTML 打包
├─ template.html               # 离线单页前端（HTML/CSS/JS 全部内联）
├─ questions.json              # 构建生成的统一题库（348 题）
├─ bank/                       # 按章节拆分的 Python 题库源文件
│  ├─ ch01.py ... ch08.py      # 318 道精编题
│  └─ exam2025.py              # 30 道 2025 真题
├─ QUESTION_BANK_SPEC.md       # 题库字段规范与维护说明
├─ 微机原理刷题.html            # 可直接打开的离线成品
├─ 微机原理刷题.apk             # 已签名 Android 安装包
├─ docs/screenshot.png         # 应用首页截图
└─ android/                    # 原生 WebView 工程（无 Gradle/AndroidX）
   ├─ AndroidManifest.xml
   ├─ build.ps1                # 命令行构建、对齐、签名与校验
   ├─ src/.../MainActivity.java
   ├─ assets/index.html        # 构建时由网页成品复制
   ├─ res/  tools/  branding/
   └─ README.md                # Android 端构建说明
```

## 本地构建

环境要求：Python 3.10+（网页构建仅用标准库）。

```powershell
# 从 bank/*.py 校验并同步生成 questions.json 与 微机原理刷题.html
python -X utf8 build.py

# 只从现有 questions.json 重新生成 HTML
python -X utf8 build.py --from-json
```

构建脚本会检查字段完整性、题号/题干唯一性、选项数量、答案范围、题型与标签等约束。

### 重新构建 Android APK

需要 PowerShell 7、JDK 21（含 `javac`、`keytool`）、Android SDK Platform 35 与 Build-Tools 35.0.0。

```powershell
$env:ANDROID_HOME = 'C:\path\to\android-sdk'
$env:JAVA_HOME = 'C:\path\to\jdk-21'
pwsh -NoProfile -File .\android\build.ps1
```

脚本会调用 `python build.py --from-json` 重新生成网页、复制为 `android/assets/index.html`，再依次编译资源与 Java、生成 DEX、对齐 APK、签名并校验，最终覆盖根目录的 `微机原理刷题.apk`。

- 首次在本地构建且没有 `android/keystore/keystore.properties` 时，脚本会自动生成一把**仅供本地开发测试的密钥**（位于被 `.gitignore` 忽略的 `android/keystore/`）。
- 正式发布请使用自己的密钥：把密钥库文件与 `keystore.properties` 放在 `android/keystore/`。配置格式见 `android/README.md`；**不要提交密钥库或口令**。
- 更新已有安装时请保持签名密钥一致，并在设置页导出备份。

## 题库维护

1. 修改 `bank/*.py` 中对应章节的 `QUESTIONS` 列表；字段规范见 `QUESTION_BANK_SPEC.md`。
2. 运行 `python -X utf8 build.py`，脚本会同步 `questions.json` 与 `微机原理刷题.html`。
3. 若要把 APK 一并更新，再运行 `android/build.ps1`。

题号（如 `Q001`）用于保存答题历史，已发布的题号应保持稳定。题目中的 `source` 字段是原课程复习资料的内部定位锚点，原始课件/转写未随仓库发布。

## 说明与许可

- **代码**（构建脚本、前端模板、Android 封装等）采用 [MIT License](LICENSE)。
- **题库与解析**基于课程学习资料整理，仅供学习交流使用，原始课程资料的相关权利归其原作者/课程方所有，不随 MIT 许可转让；请勿用于商业用途。题目与解析经人工与 AI 辅助多轮校对，仍可能有疏漏，欢迎通过 Issue 指正。
- 本项目为个人课程复习作品，与学校及课程教师无隶属或背书关系；应用名称、图标仅用于标识本刷题工具。
