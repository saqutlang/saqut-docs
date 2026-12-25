---
title: "buffer"
description: "İkili veri kurmak ve okumak: sayılar ve metin bayt olarak."
---

Bir dosya biçimi ya da ağ iletisi çoğu zaman, sayıların belli yerlerde durduğu bir bayt dizisidir. `buffer` modülü böyle baytlar yazar ve geri okur.

```saqut title="first.sqt"
import { newBuffer, newBufferReader, Buffer, BufferReader } from "buffer";

Result<void> work() {
    let out : Buffer = newBuffer();
    out.writeInt(7);
    out.writeString("hi");
    let data : byte[] = out.toBytes();
    print(data.toString());

    let input : BufferReader = newBufferReader(data);
    print(input.readInt()?);
    print(input.readString()?);
    print(input.remaining());
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
[7, 0, 0, 0, 2, 0, 0, 0, 104, 105]
7
hi
0
```

`writeInt` dört bayt yazar. `writeString` önce metnin uzunluğunu (dört bayt), sonra baytlarını yazar; böylece `readString` metnin nerede bittiğini bilir. Yazdığınız sırayla okuyun.

7 sayısı `7, 0, 0, 0` olarak görünür: en küçük bayt önce gelir. Bu sıraya **little endian** denir. Öteki sıra, **big endian**, en büyük baytı önce koyar; birçok ağ biçimi onu kullanır.

## Yazma

- `struct Buffer`
- `Buffer newBuffer()`<br />boş, little endian
- `Buffer newBuffer(bigEndian : bool)`<br />`true` big endian yazar
- `writeByte(byte)`<br />bir bayt
- `writeShort(int)`<br />iki bayt, alttaki 16 bit
- `writeInt(int)`, `writeLong(long)`<br />dört ve sekiz bayt; `uint` ya da `ulong`'u `value as int` ya da `as long` ile yazın
- `writeDouble(double)`<br />sekiz bayt
- `writeBytes(byte[])`<br />baytlar olduğu gibi, uzunluksuz
- `writeString(string)`<br />uzunluk ve baytlar
- `byte[] toBytes()`<br />yazılanların bir kopyası

## Okuma

- `struct BufferReader`
- `BufferReader newBufferReader(data : byte[])`
- `BufferReader newBufferReader(data : byte[], bigEndian : bool)`
- `int remaining()`<br />henüz okunmamış bayt sayısı

Şunların her biri bir [`Result`](/tr/errors/) döndürür:

- `Result<byte> readByte()`
- `Result<int> readShort()`<br />0 ile 65535 arası
- `Result<int> readInt()`
- `Result<long> readLong()`
- `Result<double> readDouble()`
- `Result<byte[]> readBytes(count : int)`
- `Result<string> readString()`

```saqut title="all.sqt"
import { newBuffer, newBufferReader, Buffer, BufferReader } from "buffer";

Result<void> work() {
    let out : Buffer = newBuffer(true); // big endian
    out.writeByte(1);
    out.writeShort(258);
    out.writeLong(5000000000);
    out.writeDouble(2.5);
    out.writeBytes([9, 8]);
    let data : byte[] = out.toBytes();
    print(data.length);
    print(data.slice(0, 3).toString());

    let input : BufferReader = newBufferReader(data, true);
    print(input.readByte()?);
    print(input.readShort()?);
    print(input.readLong()?.toString());
    print(input.readDouble()?.toString());
    print(input.readBytes(2)?.toString());
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
21
[1, 1, 2]
1
258
5000000000
2.5
[9, 8]
```

## Bayt yetmezse

Sonu geçen okuma hatadır; konum yerinden oynamaz.

```saqut title="short.sqt"
import { newBufferReader, BufferReader } from "buffer";

int main() {
    let input : BufferReader = newBufferReader([1, 0]);
    let number : int = input.readInt() catch e {
        print(e.message);
        yield -1;
    };
    print(number);
    print(input.remaining());
    return 0;
}
```

```text output
readInt: 4 bytes wanted at byte 0, 2 left
-1
2
```

## Alıştırma

Bir buffer'a iki ad yazın ve döngüyle geri okuyun.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { newBuffer, newBufferReader, Buffer, BufferReader } from "buffer";

Result<void> work() {
    let out : Buffer = newBuffer();
    for (const name : string in ["Ada", "Kim"]) {
        out.writeString(name);
    }
    let input : BufferReader = newBufferReader(out.toBytes());
    while (input.remaining() > 0) {
        print(input.readString()?);
    }
    return;
}

int main() {
    work() catch e {
        print(e.message);
    };
    return 0;
}
```

```text output
Ada
Kim
```

</details>
