---
title: "buffer"
description: "İkili veri kurmak ve okumak: sayılar ve metin bayt olarak."
tableOfContents:
  maxHeadingLevel: 4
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

## Başvuru

Her ad `"buffer"`'dan import ister; metotlar istemez.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler.

### newBuffer

```saqut signature
Buffer newBuffer()
Buffer newBuffer(bigEndian : bool)
```

Boş bir buffer verir.

**Parametreler**

- **bigEndian** (`bool`): `true` sayıları big endian yazar; varsayılan little endian'dır

### Buffer

```saqut signature
struct Buffer {
    data : byte[];
    bigEndian : bool;
}
```

Yazılmakta olan baytlar. [`newBuffer`](/tr/buffer/#newbuffer) ile kurulur.

**Alanlar**

- **data** (`byte[]`): o ana kadar yazılan baytlar
- **bigEndian** (`bool`): sayıların bayt sırası; iki yazma arasında değiştirebilirsiniz

#### Buffer.writeByte

```saqut signature
void writeByte(value : byte)
```

Bir bayt yazar.

**Parametreler**

- **value** (`byte`): bayt

#### Buffer.writeShort

```saqut signature
void writeShort(value : int)
```

İki bayt yazar: değerin alttaki 16 biti (70000, 4464 olarak geri okunur).

**Parametreler**

- **value** (`int`): 0-65535 arası sayı

#### Buffer.writeInt

```saqut signature
void writeInt(value : int)
```

Dört bayt yazar. `uint`'i `value as int` ile yazın.

**Parametreler**

- **value** (`int`): sayı

#### Buffer.writeLong

```saqut signature
void writeLong(value : long)
```

Sekiz bayt yazar. `ulong`'u `value as long` ile yazın.

**Parametreler**

- **value** (`long`): sayı

#### Buffer.writeDouble

```saqut signature
void writeDouble(value : double)
```

Bir `double`'ı sekiz bayt olarak yazar.

**Parametreler**

- **value** (`double`): sayı

#### Buffer.writeBytes

```saqut signature
void writeBytes(data : byte[])
```

Baytları olduğu gibi, uzunluksuz yazar.

**Parametreler**

- **data** (`byte[]`): baytlar

#### Buffer.writeString

```saqut signature
void writeString(text : string)
```

UTF-8 biçiminin uzunluğunu (dört bayt), sonra baytlarını yazar.

**Parametreler**

- **text** (`string`): metin

#### Buffer.toBytes

```saqut signature
byte[] toBytes()
```

Yazılan her şeyin bir kopyasını verir.

### newBufferReader

```saqut signature
BufferReader newBufferReader(data : byte[])
BufferReader newBufferReader(
    data : byte[],
    bigEndian : bool
)
```

İlk bayttan başlayan bir okuyucu verir. Veri kopyalanmaz.

**Parametreler**

- **data** (`byte[]`): okunacak baytlar
- **bigEndian** (`bool`): `true` sayıları big endian okur; varsayılan little endian'dır

### BufferReader

```saqut signature
struct BufferReader {
    data : byte[];
    at : int;
    bigEndian : bool;
}
```

Okunmakta olan baytlar. [`newBufferReader`](/tr/buffer/#newbufferreader) ile kurulur.

**Alanlar**

- **data** (`byte[]`): okunacak baytlar
- **at** (`int`): sıradaki baytın konumu
- **bigEndian** (`bool`): sayıların bayt sırası; iki okuma arasında değiştirebilirsiniz

#### BufferReader.remaining

```saqut signature
int remaining()
```

Henüz okunmamış bayt sayısını verir.

#### BufferReader.readByte

```saqut signature
Result<byte> readByte()
```

Bir bayt okur.

**Hatalar**: Yeterli bayt kalmamıştır. Konum oynamaz.

**Hata tipi**: `InvalidData`.

#### BufferReader.readShort

```saqut signature
Result<int> readShort()
```

İki baytı 0-65535 arası sayı olarak okur.

**Hatalar**: Yeterli bayt kalmamıştır. Konum oynamaz.

**Hata tipi**: `InvalidData`.

#### BufferReader.readInt

```saqut signature
Result<int> readInt()
```

Dört bayt okur. `uint` için `value as uint` kullanın.

**Hatalar**: Yeterli bayt kalmamıştır. Konum oynamaz.

**Hata tipi**: `InvalidData`.

#### BufferReader.readLong

```saqut signature
Result<long> readLong()
```

Sekiz bayt okur. `ulong` için `value as ulong` kullanın.

**Hatalar**: Yeterli bayt kalmamıştır. Konum oynamaz.

**Hata tipi**: `InvalidData`.

#### BufferReader.readDouble

```saqut signature
Result<double> readDouble()
```

Sekiz bayttan bir `double` okur.

**Hatalar**: Yeterli bayt kalmamıştır. Konum oynamaz.

**Hata tipi**: `InvalidData`.

#### BufferReader.readBytes

```saqut signature
Result<byte[]> readBytes(count : int)
```

Sıradaki `count` baytı yeni bir dizi olarak verir.

**Parametreler**

- **count** (`int`): kaç bayt

**Hatalar**: `count` negatiftir ya da yeterli bayt yoktur. Konum oynamaz.

**Hata tipi**: Negatif `count` için `InvalidArgument`, bayt yetmezse `InvalidData`.

#### BufferReader.readString

```saqut signature
Result<string> readString()
```

[`Buffer.writeString`](/tr/buffer/#bufferwritestring)'in yazdığını okur.

**Hatalar**: Uzunluk kalan baytlara sığmaz ya da baytlar UTF-8 metin değildir. Konum oynamaz.

**Hata tipi**: `InvalidData`.

## Her tipte yazıp okumak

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
