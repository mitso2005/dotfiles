# Source this file from an interactive Bash shell.
[[ $- == *i* ]] || return 0

__dotfiles_dir=$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P) || return

case ":$PATH:" in
    *":$HOME/.local/bin:"*) ;;
    *) export PATH="$PATH:$HOME/.local/bin" ;;
esac

alias ..='cd ..'
alias ...='cd ../..'
alias cdp='p'

cdd() {
    cd -- "$__dotfiles_dir"
}

p() {
    if (( $# > 1 )); then
        printf 'Usage: p [project]\n' >&2
        return 2
    fi

    local root=${DOTFILES_PROJECTS_DIR:-$HOME/projects}
    local shortcuts="$HOME/.config/dotfiles/projects.conf"
    local name=${1-} destination key path
    if [[ -z $name ]]; then
        cd -- "$root"
        return
    fi

    destination=$name
    if [[ -r $shortcuts ]]; then
        while read -r key path || [[ -n $key ]]; do
            if [[ $key == "$name" && $key != \#* && -n $path ]]; then
                destination=$path
                break
            fi
        done < "$shortcuts"
    fi

    case $destination in
        /*) cd -- "$destination" ;;
        '~/'*) cd -- "$HOME/${destination:2}" ;;
        *) cd -- "$root/$destination" ;;
    esac
}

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
