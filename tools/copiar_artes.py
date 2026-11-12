"""Copia e otimiza as artes do Red Shelter usadas na página de feedback.

Uso: python tools/copiar_artes.py <pasta do repositório RedShelterGodot>
Grava em assets/: WebP para as imagens grandes, PNG para as peças pequenas (botões, ícones).
"""
import sys
from pathlib import Path

from PIL import Image

# id da página → arquivo do retrato no jogo (art/characters/portraits/).
CORREDORES = {
    "duda": "chr_duda", "iris": "chr_srv_medica_iris", "sergio": "chr_srv_medico_sergio",
    "karina": "chr_srv_engenheira_karina", "hugo": "chr_srv_engenheiro_hugo",
    "olga": "chr_srv_agricultora_olga", "joao": "chr_srv_agricultor_joao",
    "rita": "chr_srv_soldado_rita", "vitor": "chr_srv_soldado_vitor",
}

# (origem no jogo, destino em assets/, largura máxima)
GRANDES = [
    ("art/source/store/capa_1920x1080.png", "capa.webp", 1280),
    ("art/background/bairro_ceu.png", "ceu.webp", 1280),
] + [(f"art/characters/portraits/{arq}.png", f"corredores/{cid}.webp", 192) for cid, arq in CORREDORES.items()]

PEQUENAS = [
    "art/ui/buttons/btn_ambar_normal.png", "art/ui/buttons/btn_papelao_normal.png",
    "art/ui/buttons/btn_perigo_normal.png", "art/ui/buttons/btn_compensado_normal.png",
    "art/ui/icons/ui/ico_ui_check.png", "art/ui/icons/ui/ico_ui_chat.png", "art/ui/icons/ui/ico_ui_mail.png",
    "art/ui/icons/ui/ico_ui_back.png", "art/ui/icons/ui/ico_ui_journal.png",
    "art/ui/icons/ui/ico_ui_expedition.png", "art/ui/icons/ui/ico_ui_build.png", "art/ui/icons/ui/ico_ui_runners.png",
    "art/ui/icons/ui/ico_ui_shield.png", "art/ui/icons/ui/ico_ui_heart.png", "art/ui/icons/ui/ico_ui_notification.png",
]


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    jogo = Path(sys.argv[1])
    out = Path(__file__).resolve().parent.parent / "assets"
    (out / "corredores").mkdir(parents=True, exist_ok=True)
    for src, dst, largura in GRANDES:
        im = Image.open(jogo / src)
        if largura and im.width > largura:
            im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
        im.save(out / dst, "WEBP", quality=82, method=6)
    for src in PEQUENAS:
        im = Image.open(jogo / src)
        if im.width > 96 and "/icons/" in src:
            im = im.resize((96, 96), Image.LANCZOS)
        im.save(out / Path(src).name, optimize=True)
    icone = Image.open(jogo / "art/icons/icon_master_1024.png")
    icone.resize((192, 192), Image.LANCZOS).save(out / "icone_192.png", optimize=True)
    icone.resize((48, 48), Image.LANCZOS).save(out / "favicon.png", optimize=True)
    total = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
    print(f"assets/: {total // 1024} KB")


if __name__ == "__main__":
    main()
