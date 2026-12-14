<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="光郡 Guangjun — Director × AI Video Tooling" src="./assets/hero-dark.svg" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="https://www.xiaohongshu.com/user/profile/5577d0f067bc6577f09b31aa"><strong>小红书 Xiaohongshu</strong></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://www.douyin.com/user/MS4wLjABAAAA9pIgVRUjiedywCjBGTnSyQTnjLIhZigMpxxJqtdp0YA"><strong>抖音 Douyin</strong></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="https://mp.weixin.qq.com/mp/profile_ext?action=home&__biz=MzIzMTcyNTYxNQ==#wechat_redirect"><strong>微信公众号 WeChat</strong></a>
</p>

<br />

之前在剧组做商业广告导演，现在专注用 AI 重做视频生产链路——把脚本、分镜、素材、动效、审片和桌面 Agent 监控，一个个做成自己每天真在用的开源工具。

*Former commercial TVC director building open-source AI video workflows — turning pre-production, motion graphics, footage review, and multi-agent HUDs into daily production tools.*

<br />

### 01 · 策划与分镜 / Pre-Production & Storyboard

| 项目 / Project | 说明 / What it does | Stack |
| :--- | :--- | :--- |
| [**tvc-ai-director**](https://github.com/guangjun5952/tvc-ai-director) | 面向 TVC 导演的 AI 工作室 Skill 套件：串联 Brief 诊断、导演阐述、PPM、分镜与审片修改。<br/><sub>AI director skill suite connecting brief diagnosis, treatment, PPM, storyboard & review.</sub> | `Codex Skill` `Python` |
| [**production-board**](https://github.com/guangjun5952/production-board) | **拍之前，先把片子剪完。** 把口播逐字稿变成可预演、可拖拽修改的单文件 HTML 制作看板 · [在线体验](https://guangjun5952.github.io/production-board/demo/)<br/><sub>Turn a spoken script into a playable, single-file HTML pre-vis timeline.</sub> | `Claude Skill` `HTML` |
| [**script-cut-ui**](https://github.com/guangjun5952/script-cut-ui) | 短视频口播脚本时间线、情绪节奏图谱与 A/B-roll 分镜剪辑工作台。<br/><sub>Script timeline, pacing map & A/B-roll storyboard editor.</sub> | `TypeScript` `Remotion` |

### 02 · 动效、画面与素材 / Motion, Look & Assets

| 项目 / Project | 说明 / What it does | Stack |
| :--- | :--- | :--- |
| [**minimax-h3-broll-generator**](https://github.com/guangjun5952/minimax-h3-broll-generator) | 逐字稿驱动的 B-roll 规划与 T01–T21 动效模板生成 Skill。<br/><sub>Transcript-driven B-roll planning and T01–T21 motion templates.</sub> | `Codex Skill` `Python` |
| [**asset-discovery**](https://github.com/guangjun5952/asset-discovery) | 本地优先的视频素材检索、版权筛选与剪辑导出 Skill。<br/><sub>Local-first footage discovery, license-aware selection & editing exports.</sub> | `Skill` `Python` |
| [**motion-archive**](https://github.com/guangjun5952/motion-archive) | 本地动效库、预览与调用协议，内含 23 个可编辑 Remotion 动效模板。<br/><sub>Local motion asset library & 23 editable Remotion templates.</sub> | `JavaScript` `Remotion` |
| [**led-screen-film**](https://github.com/guangjun5952/led-screen-film) | 造屏翻拍：LED 点阵屏、虚拟摄像机与运动模糊 Python 视频 Skill，支持 B-roll 和透明花字。<br/><sub>LED dot-matrix screen filming, virtual camera & motion blur in Python.</sub> | `Skill` `Python` |

### 03 · 审片与桌面工具 / Review & Agent Tooling

| 项目 / Project | 说明 / What it does | Stack |
| :--- | :--- | :--- |
| [**NotchAgent**](https://github.com/guangjun5952/NotchAgent) | 原生 SwiftUI macOS 刘海灵动岛：监控 Claude Code / Codex / Antigravity / WorkBuddy，支持 iPhone 灵动岛与飞书远程审批。<br/><sub>Native macOS Dynamic Island for AI Agents with iPhone & Feishu remote control.</sub> | `SwiftUI` `macOS` |
| [**video-review-vscode**](https://github.com/guangjun5952/video-review-vscode) | 在 VS Code 里有声审片、画面画圈标注，一键复制结构化提示词给 AI 改片。<br/><sub>Video review & canvas annotation player inside VS Code for AI workflows.</sub> | `VS Code` `FFmpeg` |
| [**youtube-clipper**](https://github.com/guangjun5952/youtube-clipper) | 在 YouTube 页面框选、预览并导出视频片段的 macOS 浏览器扩展。<br/><sub>Browser extension to trim, preview and export clips directly on YouTube.</sub> | `Extension` `JS` |

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
    <img alt="End of Reel — Guangjun" src="./assets/footer-dark.svg" width="100%" />
  </picture>
</div>
