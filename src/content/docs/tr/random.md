---
title: "random"
description: "Rastgele sayılar: tekrarlanabilir olanlar ve sırlar için güvenli olanlar."
tableOfContents:
  maxHeadingLevel: 4
---

`random` modülü önceden bilemeyeceğiniz sayılar verir. **İki türü** vardır ve hangisini kullandığınız önemlidir:

| Tür | İşlevler | Nerede |
|---|---|---|
| hızlı | `randomInt`, `pick`, `shuffle`, `Random` | oyunlar, testler, benzetimler |
| güvenli | `secureBytes`, `secureInt`, `uuid` | parolalar, anahtarlar, belirteçler |

Hızlı türün çıktısının bir kısmını gören biri devamını tahmin edebilir. Onu hiçbir sır için kullanmayın.

## Başvuru

Adlar `"random"`'dan import ister; [`Random`](/tr/random/#random) metotları istemez. Gizli değerler için yalnız [`secureBytes`](/tr/random/#securebytes), [`secureInt`](/tr/random/#secureint) ve [`uuid`](/tr/random/#uuid) güvenlidir.

**Hata tipleri**: her giriş [hatasının](/tr/errors/) `type` değerini söyler. "Sistemin nedeni", tipin işletim sisteminin bildirdiği nedene göre seçildiği anlamına gelir (`NotFound`, `AlreadyExists`, `PermissionDenied`, `InvalidArgument`, `Closed`, `ConnectionFailed`, `TimedOut`, `LimitReached`, `Unsupported` ya da `Other`); `e.code` de o nedenin adını tutar, örneğin `"ENOENT"`.

### randomInt

```saqut signature
int randomInt(low : int, high : int)
```

`low` ile `high` arasında (ikisi dahil), eşit olasılıklı tam sayı.

**Parametreler**

- **low** (`int`): en küçük değer
- **high** (`int`): en büyük değer, dahil

**Hatalar**: `low`, `high`'dan büyükse panik verir.

### pick

```saqut signature
opt<T> pick<T>(items : T[])
```

Dizinin bir elemanı; boş dizide `null`.

**Parametreler**

- **items** (`T[]`): dizi

### shuffle

```saqut signature
void shuffle<T>(items : T[])
```

Elemanları yerinde rastgele sıraya koyar.

**Parametreler**

- **items** (`T[]`): dizi

### Random

```saqut signature
class Random {
    Random(seed : ulong);
}
```

Kendi üreteciniz: aynı tohum her bilgisayarda aynı diziyi verir. Bir nesne bir thread'e aittir.

**Parametreler**

- **seed** (`ulong`): başlangıç sayısı

#### Random.nextUlong

```saqut signature
ulong nextUlong()
```

Dizinin sıradaki 64 biti.

#### Random.randomInt

```saqut signature
int randomInt(low : int, high : int)
```

[`randomInt`](/tr/random/#randomint) gibi, bu diziden.

**Parametreler**

- **low** (`int`): en küçük değer
- **high** (`int`): en büyük değer, dahil

**Hatalar**: `low`, `high`'dan büyükse panik verir.

#### Random.randomLong

```saqut signature
long randomLong(low : long, high : long)
```

[`randomLong`](/tr/random/#randomlong) gibi, bu diziden.

**Parametreler**

- **low** (`long`): en küçük değer
- **high** (`long`): en büyük değer, dahil

**Hatalar**: `low`, `high`'dan büyükse panik verir.

#### Random.randomDouble

```saqut signature
double randomDouble()
```

[`randomDouble`](/tr/random/#randomdouble) gibi, bu diziden.

#### Random.randomBool

```saqut signature
bool randomBool()
```

[`randomBool`](/tr/random/#randombool) gibi, bu diziden.

#### Random.randomBytes

```saqut signature
byte[] randomBytes(count : int)
```

[`randomBytes`](/tr/random/#randombytes) gibi, bu diziden.

**Parametreler**

- **count** (`int`): kaç bayt

**Hatalar**: `count` negatifse panik verir.

### uuid

```saqut signature
Result<string> uuid()
```

Yeni rastgele bir kimlik (UUID sürüm 4), 36 küçük harfli karakter.

**Hatalar**: Sistem rastgele bayt veremez.

**Hata tipi**: Sistemin nedeni.

### secureInt

```saqut signature
Result<int> secureInt(low : int, high : int)
```

[`randomInt`](/tr/random/#randomint) gibi, gizli değerler için uygun.

**Parametreler**

- **low** (`int`): en küçük değer
- **high** (`int`): en büyük değer, dahil

**Hatalar**: Sistem rastgele bayt veremezse hata. `low`, `high`'dan büyükse panik.

**Hata tipi**: Sistemin nedeni.

### secureBytes

```saqut signature
Result<byte[]> secureBytes(count : int)
```

Parola, anahtar ve jeton için uygun `count` bayt; işletim sisteminden gelir.

**Parametreler**

- **count** (`int`): kaç bayt

**Hatalar**: Sistem veremezse hata. `count` negatifse panik.

**Hata tipi**: Sistemin nedeni.

### randomLong

```saqut signature
long randomLong(low : long, high : long)
```

[`randomInt`](/tr/random/#randomint) gibi, `long` için.

**Parametreler**

- **low** (`long`): en küçük değer
- **high** (`long`): en büyük değer, dahil

**Hatalar**: `low`, `high`'dan büyükse panik verir.

### randomDouble

```saqut signature
double randomDouble()
```

0'dan 1'e kadar (1 hariç) bir sayı.

### randomBool

```saqut signature
bool randomBool()
```

`true` ya da `false`.

### randomBytes

```saqut signature
byte[] randomBytes(count : int)
```

`count` rastgele bayt.

**Parametreler**

- **count** (`int`): kaç bayt

**Hatalar**: `count` negatifse panik verir.

### shuffleWith

```saqut signature
void shuffleWith<T>(
    items : T[],
    generator : Random
)
```

[`shuffle`](/tr/random/#shuffle) gibi; sırayı tohumlu üreteç belirler.

**Parametreler**

- **items** (`T[]`): dizi
- **generator** (`Random`): bir [`Random`](/tr/random/#random)

### pickWith

```saqut signature
opt<T> pickWith<T>(
    items : T[],
    generator : Random
)
```

[`pick`](/tr/random/#pick) gibi; seçimi tohumlu üreteç yapar.

**Parametreler**

- **items** (`T[]`): dizi
- **generator** (`Random`): bir [`Random`](/tr/random/#random)

## Hızlı rastgelelik

```saqut title="first.sqt"
import { randomInt, pick, shuffle } from "random";

int main() {
    let die : int = randomInt(1, 6);
    print((die >= 1 && die <= 6).toString());

    let fruits : string[] = ["apple", "pear", "plum"];
    let fruit : string = pick(fruits) ?? "none";
    print(fruits.contains(fruit).toString());

    shuffle(fruits);
    print(fruits.length);
    return 0;
}
```

```text output
true
true
3
```

```saqut title="more.sqt"
import { randomLong, randomDouble, randomBool, randomBytes } from "random";

int main() {
    let big : long = randomLong(1000, 2000);
    let part : double = randomDouble();
    let coin : bool = randomBool();
    let bytes : byte[] = randomBytes(5);
    print((big >= 1000 && big <= 2000).toString());
    print((part >= 0.0 && part < 1.0).toString());
    print((coin || !coin).toString());
    print(bytes.length);
    return 0;
}
```

```text output
true
true
true
5
```

Değerler her çalıştırmada değişir, bu yüzden örnekler yalnız aralıkta olduklarını denetliyor.

## Tekrarlanabilir: tohum

**Tohum** (seed), başlangıç sayısıdır. Aynı tohum her bilgisayarda aynı diziyi verir. Bir testi ya da oyunu aynen tekrar oynatmak gerektiğinde işe yarar.

```saqut title="seeded.sqt"
import { Random, shuffleWith, pickWith } from "random";

int main() {
    let dice : Random = new Random(2026);
    print(dice.randomInt(1, 6));
    print(dice.randomInt(1, 6));
    print(dice.randomInt(1, 6));
    print(dice.randomLong(0, 1000000000000).toString());
    print(dice.randomDouble().toString());
    print(dice.randomBool().toString());
    print(dice.randomBytes(3).toString());
    print(dice.nextUlong().toString());

    let cards : string[] = ["A", "K", "Q", "J"];
    shuffleWith(cards, dice);
    print(cards.join(" "));
    print(pickWith(cards, dice) ?? "none");
    return 0;
}
```

```text output
5
3
2
351472784123
0.87209225127753
true
[193, 19, 10]
13820447198497471279
Q K J A
K
```

## Güvenli rastgelelik

Bunlar işletim sistemine sorar. İstek başarısız olabileceği için [`Result`](/tr/errors/) döndürürler.

```saqut title="secure.sqt"
import { secureBytes, secureInt, uuid } from "random";

Result<void> work() {
    let key : byte[] = secureBytes(32)?;
    print(key.length);
    let pin : int = secureInt(0, 9999)?;
    print((pin >= 0 && pin <= 9999).toString());
    let id : string = uuid()?;
    print(id.length);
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
32
true
36
```

## Yanlışlar

`high`'dan büyük bir `low` ve negatif bir sayı programdaki yanlışlardır; program panik ile durur.

```saqut title="bad.sqt"
import { randomInt } from "random";

int main() {
    print(randomInt(6, 1));
    return 0;
}
```

```text panic
panic: low (6) is greater than high (1) at bad.sqt:4:11
```

## Alıştırma

Aynı tohumlu iki üretecin aynı 100 sayıyı verdiğini denetleyin.

<details>
<summary>Cevap</summary>

```saqut title="ans.sqt"
import { Random } from "random";

int main() {
    let first : Random = new Random(7);
    let second : Random = new Random(7);
    let same : bool = true;
    for (let i : int = 0; i < 100; i += 1) {
        if (first.randomInt(1, 100) != second.randomInt(1, 100)) {
            same = false;
        }
    }
    print(same.toString());
    return 0;
}
```

```text output
true
```

</details>
