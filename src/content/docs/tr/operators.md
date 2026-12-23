---
title: "Operatörler"
description: "Operatörler bir ya da iki değerden yeni bir değer hesaplar; sırayı öncelik belirler."
---

**Operatör**, bir ya da iki değerden yeni bir değer hesaplayan işarettir; örneğin `+`.

```saqut title="first.sqt"
int main() {
    print(2 + 3 * 4);
    print((2 + 3) * 4);
    print(17 / 5);
    print(17 % 5);
    return 0;
}
```

```text output
14
20
3
2
```

## Aritmetik

| Operatör | Anlamı |
|---|---|
| `+` `-` `*` | toplama, çıkarma, çarpma |
| `/` | bölme |
| `%` | bölmeden kalan |

İki tam sayının bölümü yine tam sayıdır: küsurat atılır, bu yüzden `17 / 5` sonucu `3`'tür. `%` artanı verir: `2`. Negatif sayılarda küsurat sıfıra doğru atılır ve kalan, soldaki sayının işaretini taşır. Sonuçta küsurat istiyorsanız iki taraf da `double` olmalıdır.

```saqut title="negative.sqt"
int main() {
    print(-17 / 5);
    print(-17 % 5);
    print((17.0 / 5.0).toString());
    return 0;
}
```

```text output
-3
-2
3.4
```

## decimal

Aritmetik operatörler ve karşılaştırmalar [`decimal`](/tr/decimal/) ile de çalışır; bit operatörleri çalışmaz. `*` ve `/`, virgülden sonraki 18. basamaktan ötesini yuvarlamadan atar.

```saqut title="dec.sqt"
int main() {
    let two : decimal = 2;
    let three : decimal = 3;
    print((two / three).toString());
    return 0;
}
```

```text output
0.666666666666666666
```

## Gerçekçi bir örnek

```saqut title="clock.sqt"
int main() {
    const totalSeconds : int = 3725;
    let hours : int = totalSeconds / 3600;
    let minutes : int = totalSeconds % 3600 / 60;
    let seconds : int = totalSeconds % 60;
    print(hours.toString() + ":" + minutes.toString() + ":" + seconds.toString());
    return 0;
}
```

```text output
1:2:5
```

## İşlem önceliği

İlk uygulanandan son uygulanana doğru. Aynı satırdakiler soldan sağa işlenir.

| Sıra | Operatörler |
|---|---|
| 1 | `x.ad`, `x[i]`, `f()` |
| 2 | `-x`, `!x`, `~x` |
| 3 | `as` |
| 4 | `*` `/` `%` |
| 5 | `+` `-` |
| 6 | `<<` `>>` |
| 7 | `&` |
| 8 | `^` |
| 9 | `\|` |
| 10 | `<` `<=` `>` `>=` |
| 11 | `==` `!=` |
| 12 | `&&` |
| 13 | `\|\|` |
| 14 | `??` |

Sıra ilk bakışta anlaşılmıyorsa parantez kullanın. `??` [opt ve boş değer](/tr/optional/) sayfasında anlatılır.

## Bit operatörleri

Bunlar tam sayının tek tek bitleri üzerinde çalışır:

```saqut title="bits.sqt"
int main() {
    print(6 & 3);
    print(6 | 3);
    print(6 ^ 3);
    print(~6);
    print(1 << 4);
    print(32 >> 2);
    return 0;
}
```

```text output
2
7
5
-7
16
8
```

## Sık yapılan yanlış

Karşılaştırmalar zincirlenemez:

```saqut title="chain.sqt"
int main() {
    let x : int = 5;
    let inside : bool = 0 < x < 10;
    return 0;
}
```

```text error
chain.sqt:3:31: error: comparisons do not chain: `<` and `<` cannot be written together [ComparisonChain]
hint: use parentheses: `(a < b) == c`
```

`0 < x && x < 10` yazın.

## Alıştırma

4729 sayısının son basamağını ve ilk basamağını yazdırın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    const number : int = 4729;
    print(number % 10);
    print(number / 1000);
    return 0;
}
```

```text output
9
4
```

</details>

Sırada: [tip dönüşümü](/tr/type-casting/).
