#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$BASE_DIR"

# 1. Инициализация Git с веткой master
if [ ! -d ".git" ]; then
    git init
    git symbolic-ref HEAD refs/heads/master
elif git rev-parse --verify HEAD >/dev/null 2>&1; then
    git checkout -B master
else
    git symbolic-ref HEAD refs/heads/master
fi

git config core.quotepath false

# Исключаем системный мусор macOS
if [ ! -f ".gitignore" ]; then
    printf ".DS_Store\n._*\n" > .gitignore
fi

# 2. Отдельный коммит для каждого нового/изменённого/удалённого файла
echo "--> Коммитим файлы по одному..."
count=0
while IFS= read -r -d '' file; do
    git add -A -- "$file"
    if git commit -m "add: $file" --quiet 2>/dev/null; then
        count=$((count + 1))
        echo "  [$count] $file"
    fi
done < <(git ls-files --others --modified --deleted --exclude-standard -z)
echo "--> Новых коммитов: $count"

# 3. Флаги (по умолчанию пуш во все зеркала)
ALL=true
GITHUB_SKOVNATS=false
GITHUB_OPA=false
GITLAB=false
CODEBERG=false
GITFLIC=false
SOURCEFORGE=false
GITEA=false

if [ $# -gt 0 ]; then
    ALL=false
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --all) ALL=true; shift ;;
            --github-skovnats) GITHUB_SKOVNATS=true; shift ;;
            --github-opa) GITHUB_OPA=true; shift ;;
            --gitlab) GITLAB=true; shift ;;
            --codeberg) CODEBERG=true; shift ;;
            --gitflic) GITFLIC=true; shift ;;
            --sourceforge) SOURCEFORGE=true; shift ;;
            --gitea) GITEA=true; shift ;;
            *) echo "Unknown option: $1"; exit 1 ;;
        esac
    done
fi

should_run() {
    [[ "$ALL" == "true" ]] || [[ "$1" == "true" ]]
}

push_mirror() {
    local name="$1"
    local url="$2"
    echo "===> Sync to $name"
    git remote remove "$name" 2>/dev/null || true
    git remote add "$name" "$url"
    if git push "$name" master:master --force; then
        git push "$name" --tags --force 2>/dev/null || true
        echo "OK: $name"
    else
        echo "FAILED: $name (проверьте SSH-ключ, права на force-push или лимит размера файла)"
    fi
}

# 4. Синхронизация со всеми зеркалами (SSH для беспарольного пуша)
should_run "$GITHUB_SKOVNATS" && push_mirror "origin"      "git@github.com:skovnats/sve-archive.git"
should_run "$GITHUB_OPA"      && push_mirror "github-opa"  "git@github.com:Opa-Collective/sve-archive.git"
should_run "$GITLAB"          && push_mirror "gitlab"      "git@gitlab.com:opa-collective/sve-archive.git"
should_run "$CODEBERG"        && push_mirror "codeberg"    "ssh://git@codeberg.org/skovnats/sve-archive.git"
should_run "$GITFLIC"         && push_mirror "gitflic"     "git@gitflic.ru:skovnats/sve-archive.git"
should_run "$SOURCEFORGE"     && push_mirror "sourceforge" "ssh://skovnats@git.code.sf.net/p/sve-archive/code"
should_run "$GITEA"           && push_mirror "gitea"       "git@gitea.com:skovnats/sve-archive.git"

echo "===> ALL DONE"