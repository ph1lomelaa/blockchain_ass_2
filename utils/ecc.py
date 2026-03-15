from tinyec import registry
from .aes import encrypt_cbc, decrypt_cbc
import secrets
import hashlib


def ecc_point_to_256_bit_key(point):
    sha = hashlib.sha256(int.to_bytes(point.x, 32, 'big'))
    sha.update(int.to_bytes(point.y, 32, 'big'))
    return sha.digest()

def encrypt_ecc(plain: bytes, public_key):
    curve = registry.get_curve('secp256r1')
    c_priv_key = secrets.randbelow(curve.field.n)
    c_pub_key = c_priv_key * curve.g

    shared_secret = c_priv_key * public_key
    shared_key = ecc_point_to_256_bit_key(shared_secret)

    encrypted = encrypt_cbc(plain, shared_key)

    return encrypted, c_pub_key

def decrypt_ecc(cipher: bytes, c_pub_key, private_key):
    shared_secret = private_key * c_pub_key
    shared_key = ecc_point_to_256_bit_key(shared_secret)

    decrypted = decrypt_cbc(cipher, shared_key)

    return decrypted
