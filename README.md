# EvanMeek 的 i3 桌面設定

這份 2020 年的 [dotfiles 分支](https://github.com/ChampollionD/dotfiles) 收錄 i3、Polybar 與 Doom Emacs 設定。先看 [桌面預覽](dotfiles.png)，再挑需要的設定逐項比對。

## 從一個設定檔開始

1. 在 [i3 設定](i3/config) 核對快捷鍵與啟動程式。先備份自己的設定，避免整份覆蓋家目錄。
2. 在 [Polybar Nord 設定](polybar/nord-config) 核對字型、網路介面與模組。不同桌面的裝置名稱可能不同。
3. 如需天氣資訊，先在 [天氣腳本](polybar/scripts/openweathermap-fullfeatured.sh) 更改城市。這會把查詢送至 OpenWeather。

## 選用的連線功能

啟動 Polybar 前，可透過本機工作階段提供 `POLYBAR_GITHUB_TOKEN` 給 GitHub 通知模組，以及 `OPENWEATHER_API_KEY` 給天氣腳本。未提供天氣金鑰時，腳本會直接結束。

請勿將權杖寫入追蹤中的設定檔，也不要沿用舊版中的值。
