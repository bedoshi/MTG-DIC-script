# MTG-DIC-script

Wisdom-guild様でダウンロードできる辞書データを次の形に変換するスクリプトです。内容としてはただのテキスト置換です。
- 元データ形式: 《日本語名/英語名》
- 変換先: 日本語名
- 変換先: 英語名

## e.g. 《太陽の指輪/Sol Ring》

この場合は次の2つを辞書データとして作成する。
- 太陽の指輪
- Sol Ring

## Usage

変換元ファイルをパラメータで渡してください。
`python create_dic.py your_file_name.txt`
