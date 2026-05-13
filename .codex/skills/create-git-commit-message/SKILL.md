---
name: create-git-commit-message
description: Git の差分や変更内容から、適切なコミットメッセージ文面だけを作成する。Codex がコミット文章、commit message、コミットタイトル、コミット本文、Conventional Commits 形式の文面、複数候補、差分に合うメッセージ案の作成を依頼されたときに使う。stage、commit、amend、push など Git 履歴を変更する操作は行わない。
---

# Create Git Commit Message

## 概要

このスキルは、Git の変更内容を読んでコミットメッセージの文面を作るために使う。コミット自体は作成せず、必要に応じて subject、body、複数候補、または `feat:` / `fix:` などの形式を提案する。

## ワークフロー

1. 変更内容を確認する:
   - ユーザーが差分や変更説明を渡している場合は、それを主な材料にする。
   - ローカルリポジトリで作業している場合は、`git status --short` で変更ファイルを確認する。
   - staged の変更がある場合は `git diff --cached --stat` と `git diff --cached` を見る。
   - staged がない場合は `git diff --stat` と `git diff` を見る。
   - untracked ファイルがある場合は、必要な範囲でファイル名や内容を確認する。

2. 既存スタイルを確認する:
   - 可能なら `git log --oneline -5` を見て、subject の長さ、言語、prefix の有無を合わせる。
   - Conventional Commits が使われている履歴なら `feat:`、`fix:`、`chore:` などを使う。
   - 履歴に明確な規則がなければ、短く具体的な命令形の subject を作る。

3. メッセージを作る:
   - 1 行で十分な変更なら subject だけを出す。
   - 背景、影響範囲、移行、注意点がある変更なら body も付ける。
   - 変更が複数の意味を持つ場合は、1 つに無理にまとめず複数候補を出す。
   - ユーザーが日本語を使っている場合は、特に指定がない限り日本語の文面を優先する。

4. 出力を整える:
   - まず最もおすすめのメッセージを 1 つ提示する。
   - 必要なら「短め」「詳しめ」「Conventional Commits」などの代替案を追加する。
   - 実行用コマンドは、ユーザーが求めた場合だけ添える。

## 出力例

短い subject だけでよい場合:

```text
データ分析用の adstock 関数を追加
```

Conventional Commits 形式の場合:

```text
feat: add adstock function for analysis scripts
```

body も必要な場合:

```text
分析用の adstock 関数を追加

広告効果の残存率を指定して時系列データへ反映できるようにした。
後続の特徴量作成やモデル検証で再利用できる関数として切り出している。
```

## 方針

リポジトリに既存のスタイルがある場合はそれに従う。明確なスタイルがない場合は、短い命令形の subject を使う:

- `Add user settings import`
- `Fix checkout validation error`
- `Refactor report export handling`

`feat:`、`fix:`、`chore:` のような conventional commit prefix は、直近のコミット履歴で使われている場合だけ使う。

## 安全ルール

- このスキルでは `git add`、`git commit`、`git commit --amend`、`git reset`、`git clean`、`git push` を実行しない。
- ファイルを編集しない。目的はコミット文面の作成だけに限定する。
- secret や機密情報が diff に含まれている可能性がある場合は、文面に具体値を含めない。
- 差分が複数の無関係な変更を含む場合は、1 つの曖昧な文面にまとめず、分割したメッセージ案を提示する。

## よく使うコマンド

```bash
git status --short
git diff --stat
git diff
git diff --cached --stat
git diff --cached
git log --oneline -5
```

## 最終応答

最終応答は簡潔にする。おすすめのコミットメッセージを先に出し、必要に応じて代替案を続ける。コミットを実行したような表現はしない。
