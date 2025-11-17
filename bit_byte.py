def bit_stuffing(byte_data):
    bitstream = ''.join(f"{byte:08b}" for byte in byte_data)
    stuffed_bitstream = []
    consecutive_ones = 0

    for bit in bitstream:
        stuffed_bitstream.append(bit)

        if bit == '1':
            consecutive_ones += 1
            if consecutive_ones == 5:
                stuffed_bitstream.append('0')
                consecutive_ones = 0
        else:
            consecutive_ones = 0

    stuffed_bytes = []
    for i in range(0, len(stuffed_bitstream), 8):
        byte = stuffed_bitstream[i:i+8]
        stuffed_bytes.append(int(''.join(byte), 2))

    return stuffed_bytes

def byte_stuffing(data, start_end_delim=0x7E, escape_byte=0x7D):
    stuffed_data = []

    for byte in data:
        if byte == start_end_delim:
            stuffed_data.append(escape_byte)
            stuffed_data.append(start_end_delim ^ 0x20)
        elif byte == escape_byte:
            stuffed_data.append(escape_byte)
            stuffed_data.append(escape_byte ^ 0x20)
        else:
            stuffed_data.append(byte)

    return stuffed_data

def byte_and_bit_stuffing(data, start_end_delim=0x7E, escape_byte=0x7D):
    stuffed_data = byte_stuffing(data, start_end_delim, escape_byte)
    stuffed_data = bit_stuffing(stuffed_data)

    return stuffed_data

data = [0x01, 0x7E, 0xAB, 0x7D, 0x7E]
stuffed = byte_stuffing(data)

print(f"Original Data: {data}")
print(f"Byte Stuffed Data: {stuffed}")

data = [0xFF, 0xF8]
stuffed = bit_stuffing(data)

print(f"Original Data: {data}")
print(f"Bit Stuffed Data: {stuffed}")

data = [0x01, 0x7E, 0xAB, 0x7D, 0x7E]
stuffed_data = byte_and_bit_stuffing(data)

print(f"Original Data: {data}")
print(f"Stuffed Data: {stuffed_data}")