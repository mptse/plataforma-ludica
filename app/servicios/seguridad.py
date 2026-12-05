"""Funciones de seguridad para las contraseñas del docente."""

import hashlib
import hmac
import secrets

ITERACIONES = 600_000


def generar_hash(contrasena: str) -> str:
    sal = secrets.token_bytes(16)
    hash_contrasena = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal,
        ITERACIONES,
    ).hex()
    return f"pbkdf2_sha256${ITERACIONES}${sal.hex()}${hash_contrasena}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    try:
        algoritmo, iteraciones_texto, sal, hash_texto = hash_guardado.split("$", 3)
        if algoritmo != "pbkdf2_sha256":
            return False
        iteraciones = int(iteraciones_texto)
        sal_bytes = bytes.fromhex(sal)
        calculado = hashlib.pbkdf2_hmac(
            "sha256",
            contrasena.encode("utf-8"),
            sal_bytes,
            iteraciones,
        ).hex()
        return hmac.compare_digest(calculado, hash_texto)
    except (TypeError, ValueError):
        return False
