import string 

def xor_bytes(data, key):
    result = bytearray()
    for i in range(len(data)):
        result.append(data[i] ^ key[i % len(key)])
    return bytes(result)


charset = string.ascii_letters + string.digits
enc_flag = bytes.fromhex("277f2c0f1542560d1a11364f1535110703021f0632591347041f7b181c300143184410014f2e0618")
part_flag = b'THM{'

part_key = xor_bytes(enc_flag,part_flag)[:4]

for c in charset:
    key = part_key + c.encode()
    dec_flag = xor_bytes(enc_flag , key).decode()

    if dec_flag[-1] == '}':
        print(f"Key: {key.decode()}")
        print(f"Flag: {dec_flag}")
