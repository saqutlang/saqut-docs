---
title: "random"
description: "Rastgele sayılar: tekrarlanabilir olanlar ve sırlar için güvenli olanlar."
---

`random` modülü önceden bilemeyeceğiniz sayılar verir. **İki türü** vardır ve hangisini kullandığınız önemlidir:

| Tür | İşlevler | Nerede |
|---|---|---|
| hızlı | `randomInt`, `pick`, `shuffle`, `Random` | oyunlar, testler, benzetimler |
| güvenli | `secureBytes`, `secureInt`, `uuid` | parolalar, anahtarlar, belirteçler |

Hızlı türün çıktısının bir kısmını gören biri devamını tahmin edebilir. Onu hiçbir sır için kullanmayın.

## Hızlı rastgelelik

- `int randomInt(low : int, high : int)`<br />`low`'dan `high`'a, ikisi de dahil, hepsi eşit olasılıkla
- `long randomLong(low : long, high : long)`<br />aynısı `long` için
- `double randomDouble()`<br />0 dahil, 1 hariç arasında
- `bool randomBool()`<br />`true` ya da `false`
- `byte[] randomBytes(count : int)`<br />`count` bayt
- `void shuffle<T>(items : T[])`<br />öğeleri yerinde rastgele sıraya koyar
- `opt<T> pick<T>(items : T[])`<br />öğelerden biri; boş dizide `null`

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

`class Random`, `new Random(seed)` ile yapılır; `seed` bir `ulong`'dur. `randomInt`, `randomLong`, `randomDouble`, `randomBool`, `randomBytes` ve `ulong nextUlong()` (sonraki 64 bit) üyeleri vardır. Tohumlu üreteçle şunlar da çalışır:

- `void shuffleWith<T>(items : T[], generator : Random)`
- `opt<T> pickWith<T>(items : T[], generator : Random)`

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

Bir `Random` nesnesi tek bir iş parçacığına aittir.

## Güvenli rastgelelik

Bunlar işletim sistemine sorar. İstek başarısız olabileceği için [`Result`](/tr/errors/) döndürürler.

- `Result<byte[]> secureBytes(count : int)`<br />`count` güvenli bayt
- `Result<int> secureInt(low : int, high : int)`<br />`low`'dan `high`'a, ikisi de dahil
- `Result<string> uuid()`<br />yeni bir **UUID**: `3f2a...` gibi 36 karakterlik bir kimlik; ikisinin aynı çıkması pratikte olmaz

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
