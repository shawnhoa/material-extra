# Material Extra

![Material Extra Logo](docs/images/IMG_8191.png)

一个基于 Material 3 的个人内容站点模板，包含访客网站、独立管理端和轻量 Python 服务端。首页是一套「品牌舞台」：站点标志被画成舞台中心的小屋，二十四节气与传统／世界节日共 36 套场景围绕它重新编排，小屋会呼吸、眨眼、左右环顾。界面与数据均为该主题框架的演示内容，不包含原部署实例的文章、用户、图片、账号、接口地址或服务器配置。

<p align="center">
  <a href="https://github.com/shawnhoa/material-extra/releases/tag/v0.2.0">下载 v0.2.0</a> ·
  <a href="https://github.com/shawnhoa/material-extra">源代码</a>
</p>

## 预览

**[打开 GitHub Pages 在线模板](https://shawnhoa.github.io/material-extra/)** · [模板源码](app/demo/) · [示例文章](https://shawnhoa.github.io/material-extra/tide-table.html)

在线版是一份可以直接托管的静态刊物「星屿手记」。六篇原创文章配有六幅原创风景插画，包含首页搜索、独立文章页、封面推荐列表、目录、明暗主题、复制提示和 RSS。访客浏览模板时，文章和图片都从同一个 Pages 站点加载。

### 发布你自己的 Pages 站点

1. Fork 仓库，修改 [stories.json](app/demo/stories.json) 中的标题、日期、分类、封面和段落，图片放入 [art](app/demo/art/)。
2. 在仓库根目录运行下面的命令，生成首页、文章页和指向你站点的 RSS。预览时用浏览器打开本机 8000 端口。

   ```sh
   python scripts/build-pages.py --base-url https://YOUR-ACCOUNT.github.io/YOUR-REPO/
   python -m http.server 8000 --directory app/demo
   ```

3. 提交生成的文件，在本地运行 `git subtree push --prefix app/demo origin gh-pages`。进入仓库 **Settings → Pages → Deploy from a branch**，选择 **gh-pages / (root)**。之后每次更新文章，重复生成和推送即可。

需要登录、评论、后台编辑及图片上传时，使用下文的 Python 或 Docker 自托管版。两种版本的初始文章来自同一份公开示例。已有自托管站点升级时沿用原有数据目录。

![桌面端演示](./docs/images/demo-desktop.png)

![移动端演示](./docs/images/demo-mobile.png)

## 功能

- **品牌舞台首页**：站点标志即舞台小屋，太阳落在屋顶上方，三层山丘、草坪、小径与草丛石子构成前景；36 套节气／节日主题各自拥有独立的天空配色与两侧装饰。
- **角色化动画**：小屋缓慢浮动，双眼定时眨眼（快眨 + 主眨），视线每 14 秒左右环顾一次，笑弧呼吸；太阳光晕、光环自转、山丘极缓横移、小径与草丛各自呼吸。`prefers-reduced-motion` 下全部关闭。
- **无光效的扁平绘制**：小屋只保留纯色块与投影结构，不使用辉光、发光或描边，保证在任何背景下都与插画风格统一。
- **Material 3 访客端**：文章归档、搜索、分类、标签、公告、友链、个人资料页，明暗模式与中英文界面，响应式布局。
- **独立管理端**：文章编辑、站点外观配置、公告维护、评论审核、用户管理、举报与友链申请处理；外观面板可切换圆角、宽度、卡片样式、密度与动效等级，主题预览卡与首页使用同一套渲染逻辑。
- **图标按需子集化**：Material Symbols 从 2.1 MB 裁剪到约 26 KB（按源码实际引用生成），配合字体预加载与「字体就绪前不绘制连字文字」的保护，避免首屏出现图标文字。
- **静态资源缓存**：`send_file` 输出 ETag / Last-Modified / Cache-Control，带版本号的资源一年 immutable，字体一天，其余走 304 协商。
- **轻量服务端**：Python 标准库 HTTP 服务，数据保存在单独的数据目录；图片上传与富文本内容提供服务端校验。
- **部署友好**：Docker Compose 与 Windows、Linux/macOS 启动脚本。

## 快速开始

需要 Python 3.10+（Windows 安装时请勾选 “Add python.exe to PATH”），唯一依赖是 Pillow：

```sh
python -m pip install -r app/requirements.txt
```

Linux / macOS：

```sh
cp .env.example .env
sh run.sh
```

Windows：直接双击 **`run.cmd`**（推荐），或在终端里执行：

```bat
run.cmd
```

`run.cmd` 会自动补一份 `.env`、设置环境变量并启动服务，不依赖 PowerShell 脚本执行策略，因此从压缩包解压到「下载」目录后也能直接运行。

如果你更习惯 PowerShell，脚本文件可能带有“网络来源”标记而被系统策略拦截，此时用：

```powershell
powershell -ExecutionPolicy Bypass -File .\run.ps1
```

访客端默认监听 `http://localhost:8080`，管理端默认监听 `http://localhost:8081/admin`。**首次启动时如果 `.env` 里的 `ADMIN_PASSWORD` 为空或不足 16 位，程序会自动生成一个管理员密码并打印在控制台**，凭据保存在 `data/admin-access.json`；想固定密码，就在 `.env` 中设置 `ADMIN_PASSWORD` 并删除该文件后重启。本地脚本将管理端绑定到回环地址；生产部署应通过 HTTPS 反向代理和访问控制保护管理端。

## Docker

```sh
cp .env.example .env
docker compose up --build -d
```

Compose 将应用数据写入本地 `./data`，并只把管理端映射到本机回环接口。部署前请设置强管理员密码；需要远程管理时，请在反向代理层配置 HTTPS 与访问控制，并为数据目录设置备份和访问权限。

## 配置

环境变量见 [`.env.example`](./.env.example)。管理密码、SMTP 凭据、OAuth 密钥和验证码服务密钥只能放在本地 `.env` 或部署环境中，不能写入前端代码或提交到仓库。模板不配置任何第三方服务账号；未配置时，相应能力保持关闭。

API 路由是此模板前后端配套使用的示例接口。对接自有服务时请从 `app/blog.py`、`app/app.js` 与 `app/admin.js` 中按需修改。

## 主题与动画

```text
app/solar-themes.json    36 套主题：文案、分类、配色、季节
app/solar-calendar.json  节气日期表
app/solar_themes.py      主题选择（手动或按日期自动）
app/solar.js             舞台绘制：山丘、太阳、小屋、主题装饰
app/solar.css            舞台与角色动画的关键帧
```

新增一套主题只需在 `solar-themes.json` 里追加一条记录（`key`、`label`、`palette`、`season`、`category`），并在 `solar.js` 的 `details()` 中为它返回装饰片段。舞台、小屋与角色动画会自动复用，无需另写一套动画。

## 项目结构

```text
app/                 访客端、管理端、主题资源与 Python 服务端
data/                运行时数据目录（不纳入版本控制）
run.sh               Linux/macOS 启动脚本
run.ps1              Windows 启动脚本
compose.yaml         Docker Compose 配置
Dockerfile           容器构建文件
docs/images/         README 预览图
scripts/             语法检查与发布打包脚本
```

## 故障排查

- **Windows 双击 `run.ps1` 没反应或提示“禁止运行脚本”**：改用 `run.cmd`，或执行 `powershell -ExecutionPolicy Bypass -File .\run.ps1`。下载来的脚本会被系统标记为“网络来源”，属于正常安全限制。
- **启动报 `ModuleNotFoundError: No module named 'PIL'`**：执行 `python -m pip install -r app/requirements.txt`。
- **端口被占用**：在 `.env` 中修改 `PORT` / `ADMIN_PORT` 后重启。
- **记不清管理员密码**：删除 `data/admin-access.json`，在 `.env` 里设置新的 `ADMIN_PASSWORD`（16 位以上）后重启；若 `ADMIN_PASSWORD` 仍为空，程序会重新生成并打印。
- **数据在哪里**：全部位于 `data/blog.json`（容器部署时为挂载的数据目录），升级前请备份该目录。

## 版本

### v0.2.0

- 新增可独立部署的 GitHub Pages 静态刊物，包含原创文章、原创封面与 RSS 生成脚本。
- 自托管文章页新增五篇带封面的最近文章、跟随阅读并在正文末尾停下的侧栏、作者支持卡和 CC BY-NC-SA 4.0 许可链接。
- 复制正文后显示主题色提示，约三秒自动淡出。竖屏隐藏阅读侧栏，轮播箭头在悬停时出现。
- 作者卡名字、头像和公开联系邮箱可在管理页配置；新增运行状态页与访客外观设置。发布时将 `PUBLIC_BASE_URL` 设置为自己的公开地址，使订阅链接指向正确域名。

### v0.1.6

- 修复首屏加载遮罩只覆盖内容上方的缺陷：#app-loading 补上 ottom: 0 与背景色，加载期间覆盖整个内容区（顶部导航保留，与线上一致）。
- 遮罩在深色主题下使用对应的表面色，退出时仍走淡出过渡。

### v0.1.5

- 修复静态资源服务缺少 ormatdate 导入导致的异常：v0.1.4 中所有 CSS / JS / 字体 / 图片请求都会中断，页面只剩无样式 HTML。
- 发布包重新生成，首页、后台与主题资源恢复完整加载。

### v0.1.4

- 新增 Windows 启动器 `run.cmd`，避开 PowerShell 脚本执行策略对“网络来源”文件的拦截。
- 首次启动若未设置管理员密码，自动生成并打印，不再直接启动失败。
- `run.ps1` 支持从任意工作目录启动，缺少 `.env` 时自动补全，并在缺少 Python 时给出提示。
- README 补充 Windows 启动方式、首次运行密码行为与故障排查。

### v0.1.3

- 首页改为「品牌舞台」：站点标志作为舞台中心的小屋，36 套节气／节日主题按左右两翼重新编排装饰。
- 新增角色化动画：眨眼、视线环顾、笑弧呼吸，以及太阳、山丘、小径、草丛的分层动效。
- 小屋改为纯扁平绘制，移除辉光、描边与投影；夜间主题改用提亮配色保证轮廓。
- 图标字体按源码引用子集化，2.1 MB → 约 26 KB，并增加字体预加载与连字文字保护。
- 静态文件服务增加 ETag、Last-Modified 与 Cache-Control，支持 304 协商缓存。
- 首页字幕圆角改为跟随全局圆角预设（soft / rounded / expressive）。
- 更新桌面端与移动端演示截图。

### v0.1.2

- 将项目名称统一更正为 Material Extra。
- 串行化状态文件的读取、修改与保存，避免并发请求覆盖站点数据。
- 刷新桌面端与移动端演示截图，使仓库预览与当前模板一致。
- 忽略本地截图与界面审计数据目录，避免运行时文件进入版本控制。

### v0.1.1

- 修复关于页引用缺失角色素材和页脚演示备案资源的问题。
- 刷新桌面端演示截图，并更新发布归档。

### v0.1.0

- 首个公开版本：Material 3 访客端与管理端、Python 标准库服务端、Docker 与启动脚本。

## License

代码采用 MIT License。随本版提供的六篇示例文章及其六幅封面插画按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 提供，署名为「Material Extra 示例编辑部」。第三方字体、图标和依赖仍受各自许可约束，详见其上游项目。
