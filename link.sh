#!/usr/bin/env bash
# Recria os atalhos do índice nesta máquina, a partir de links.tsv.
# Para cada atalho: usa o caminho original se existir (lucnote); senão procura
# um clone com o mesmo repositório no GitHub, primeiro em ~/Dev (lucmac).
# Uso: ./link.sh        (pode rodar de novo a qualquer momento)
set -u
cd "$(dirname "$0")"

# nome do repositório (sem dono e sem .git) -> pasta do clone
declare -A clone
while IFS= read -r g; do
  d=${g%/.git}
  url=$(git -C "$d" remote get-url origin 2>/dev/null) || continue
  name=${url##*/}; name=${name%.git}; name=${name,,}
  # ~/Dev tem prioridade; entre os outros, fica o primeiro encontrado
  if [[ -z ${clone[$name]:-} || $d == "$HOME/Dev/"* && ${clone[$name]} != "$HOME/Dev/"* ]]; then
    clone[$name]=$d
  fi
done < <(find "$HOME" -maxdepth 4 -name .git \
  -not -path '*/node_modules/*' -not -path '*/.cache/*' -not -path '*/.local/*' \
  -not -path '*/.config/*' -not -path "$PWD/*" 2>/dev/null)

ok=0; falta=0
while IFS=$'\t' read -r atalho original repo; do
  [[ -z $atalho || $atalho == \#* ]] && continue
  alvo=""
  if [[ -e "$HOME/$original" ]]; then
    alvo="$HOME/$original"
  elif [[ $repo != - ]]; then
    nome=${repo%%:*}; sub=""; [[ $repo == *:* ]] && sub=${repo#*:}
    base=${clone[${nome,,}]:-}
    if [[ -n $base ]]; then alvo="$base${sub:+/$sub}"; fi
  fi
  if [[ -n $alvo && -e $alvo ]]; then
    mkdir -p "$(dirname "$atalho")"
    ln -sfn "$alvo" "$atalho"
    printf 'ok     %-30s -> %s\n' "$atalho" "$alvo"; ok=$((ok+1))
  else
    [[ -L $atalho ]] && rm "$atalho"
    if [[ $repo == - ]]; then motivo="só existe em ~/$original"; else motivo="clone de $repo não encontrado"; fi
    printf 'falta  %-30s (%s)\n' "$atalho" "$motivo"; falta=$((falta+1))
  fi
done < links.tsv

echo "$ok atalhos criados, $falta sem pasta nesta máquina."
