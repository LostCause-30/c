def internet_checksum(data):
    if len(data) % 2:
        data += b'\x00'

    s = 0
    for i in range(0, len(data), 2):
        w = (data[i] << 8) + data[i+1]
        s += w
        s = (s & 0xffff) + (s >> 16)
    return ~s & 0xffff

data = bytes([
0x45, 0x00, 0x00, 0x34, 0x00, 0x00, 0x40, 0x00,
0x40, 0x06, 0x00, 0x00, 0xc0, 0xa8, 0x00, 0x01,
0xc0, 0xa8, 0x00, 0xc7
])

checksum = internet_checksum(data)
print(f"Checksum: 0x{checksum:04x}")