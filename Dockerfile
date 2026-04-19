# https://docs.astral.sh/uv/guides/integration/docker/#getting-started
# https://docs.astral.sh/uv/reference/troubleshooting/reproducible-examples/#docker-image

FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

RUN apt-get update && \
    apt-get install --no-install-recommends -y \
        ca-certificates curl fonts-ipafont-gothic gcc git locales sudo tmux tzdata vim zsh && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# 作業ディレクトリの設定
WORKDIR /app

# 環境変数の設定 (ENV)
ENV PYTHONDONTWRITEBYTECODE=1
ENV UV_LINK_MODE=copy
ENV PATH="/app/.venv/bin:$PATH"

# 依存関係の先行コピーとインストール
## ライブラリのリストが書かれた「設計図」だけを先にコンテナへ入れる。
COPY pyproject.toml uv.lock .python-version ./

# uv.lockに沿って依存ライブラリのみをインストール
## --mount=type=cache: パッケージをキャッシュし、次回以降のビルドを高速化。
## --locked: uv.lockの自動更新を防ぎ、バージョンを厳密に固定。
## --no-install-project: 自作コードは含めず、外部ライブラリだけをインストール。
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project

# 上でスキップしたプロジェクト全体を現在のWORKDIRにコピー
COPY . .

# プロジェクト本体をインストールして同期を完了
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked

CMD ["sleep", "infinity"]