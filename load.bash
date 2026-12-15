# Source this file from an interactive Bash shell.
[[ $- == *i* ]] || return 0

__dotfiles_dir=$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P) || return

alias g='git'
alias gs='git status --short --branch'
alias ga='git add'
alias gc='git commit'
alias gd='git diff'
alias gds='git diff --staged'
alias gl='git log --oneline --graph --decorate -12'
alias gb='git branch'
alias gsw='git switch'
alias gnb='git switch -c'
alias gf='git fetch'
alias gpl='git pull --ff-only'
alias gp='git -c push.default=simple -c push.autoSetupRemote=true push'

if command -v starship >/dev/null; then
    export STARSHIP_CONFIG="$__dotfiles_dir/starship.toml"
    if ! declare -F starship_precmd >/dev/null; then
        eval "$(starship init bash)"
    fi
fi

dotreload() {
    source "$__dotfiles_dir/load.bash"
}

banner() {
    cat -- "$__dotfiles_dir/banner.txt"
}

if [[ -t 1 && -z ${SSH_CONNECTION:-} && -z ${__dotfiles_banner_shown:-} ]]; then
    __dotfiles_banner_shown=1
    banner
fi
