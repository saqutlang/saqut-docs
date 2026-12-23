---
title: "Lambda"
description: "Lambda, verildiği yerde yazılan adsız bir fonksiyondur."
---

**Lambda**, doğrudan bir çağrının içine yazılan adsız fonksiyondur. Bir fonksiyonun size "her elemanla ne yapayım?" diye sormasını sağlar.

```saqut title="first.sqt"
int count(numbers : int[], check : bool(int)) {
    let found = 0;
    for (const n : int in numbers) {
        if (check(n)) {
            found += 1;
        }
    }
    return found;
}

int main() {
    let numbers : int[] = [3, 8, 12, 5];
    print(count(numbers, bool(n : int) { return n > 4; }));
    return 0;
}
```

```text output
3
```

## Satır satır

- `check : bool(int)` fonksiyon alan bir parametredir: `int` alır, `bool` verir.
- `bool(n : int) { return n > 4; }` lambdadır: sonuç tipi, parametreler, gövde.

## Lambda alan dizi üyeleri

```saqut title="members.sqt"
int main() {
    let prices : int[] = [120, 40, 75];
    let limit = 50;

    let expensive : int[] = prices.filter(bool(p : int) { return p > limit; });
    let doubled : int[] = prices.map(int(p : int) { return p * 2; });
    let sum : int = prices.reduce(0, int(total : int, p : int) { return total + p; });

    print(expensive.toString());
    print(doubled.toString());
    print(sum);
    return 0;
}
```

```text output
[120, 75]
[240, 80, 150]
235
```

Lambda çevresindeki yerel değişkenleri, örneğin `limit`'i okuyabilir. Onları değiştirebilir de:

```saqut title="outer.sqt"
int main() {
    let total = 0;
    let numbers : int[] = [1, 2, 3];
    numbers.forEach(void(n : int) {
        total += n;
    });
    print(total);
    return 0;
}
```

```text output
6
```

Diğerleri `find`, `findIndex`, `any`, `all`, `count` ve `sortBy`'dır:

```saqut title="sortby.sqt"
struct City {
    name : string;
    people : int;
}

int main() {
    let cities : City[] = [{name = "B", people = 30}, {name = "A", people = 10}];
    cities.sortBy(int(c : City) { return c.people; });
    print(cities[0].name);
    return 0;
}
```

```text output
A
```

## Her dönüş tipi

Lambdanın dönüş tipi her tip olabilir: `int[](n : int) {...}`, `opt<int>() {...}`, `Result<int>(x : int) {...}` ya da `Result<void>() { return; }`. [`Result`](/tr/errors/) döndüren bir lambdanın içinde `?` ve `return Error("...")` fonksiyondaki gibi çalışır. Dışarıdaki fonksiyondan değil, lambdadan çıkarlar:

```saqut title="result.sqt"
Result<int> total(texts : string[], read : Result<int>(string)) {
    let sum = 0;
    for (const t : string in texts) {
        sum += read(t)?;
    }
    return sum;
}

Result<int> prices(texts : string[]) {
    return total(texts, Result<int>(t : string) {
        let n : int = int.parse(t)?;
        if (n < 0) {
            return Error("a price cannot be negative");
        }
        return n;
    });
}

int main() {
    let good : int = prices(["4", "6"]) catch e {
        print(e.message);
        yield 0;
    };
    print(good);
    let bad : int = prices(["4", "-6"]) catch e {
        print(e.message);
        yield 0;
    };
    return 0;
}
```

```text output
10
a price cannot be negative
```

Burada `read(t)?`, lambdanın hatasını `total` fonksiyonunu çağırana iletir.

## Sınırlar

Lambda yalnız bir çağrının argümanı olarak yazılır. Değişkende saklanamaz, `return` edilemez; adlı bir fonksiyon da onun yerine verilemez, bir lambdayla sarın.

## Sık yapılan yanlış

```saqut title="store.sqt"
int main() {
    let f : bool(int) = bool(n : int) { return n > 0; };
    return 0;
}
```

```text error
store.sqt:2:13: error: a function type can only be the type of a parameter [InvalidFunctionValue]
hint: a function cannot be stored, returned or kept in a field; pass a lambda as an argument instead
store.sqt:2:25: error: a lambda can only be written as an argument of a call [InvalidFunctionValue]
hint: it cannot be stored, returned or kept in a field
```

## Alıştırma

`["a", "tree", "is", "green"]` içinden iki harften uzun sözcükleri tutun.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int main() {
    let words : string[] = ["a", "tree", "is", "green"];
    let longer : string[] = words.filter(bool(w : string) { return w.length > 2; });
    print(longer.toString());
    return 0;
}
```

```text output
["tree", "green"]
```

</details>

Sırada: [sınıflar ve interface](/tr/classes/).
