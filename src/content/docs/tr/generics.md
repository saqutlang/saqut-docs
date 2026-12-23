---
title: "Generic'ler"
description: "Generic'ler tek bir fonksiyon ya da tipin birçok tiple çalışmasını sağlar."
---

**Generic** fonksiyon ya da tip, `T` gibi yer tutucu bir tiple bir kez yazılır ve birçok gerçek tiple kullanılır.

```saqut title="first.sqt"
T firstOf<T>(items : T[]) {
    return items[0];
}

int main() {
    let numbers : int[] = [4, 5];
    let words : string[] = ["a", "b"];
    print(firstOf(numbers));
    print(firstOf(words));
    return 0;
}
```

```text output
4
a
```

## Satır satır

`firstOf<T>` yer tutucuyu tanımlar. `firstOf(numbers)` çağrısında derleyici `T`'nin `int` olduğunu görür; siz yazmazsınız. Derleyici kullanılan her tip için ayrı bir sürüm üretir.

`T` argümanlardan çıkarılır; çağrının içine doğrudan yazılan bir diziden de: `firstOf([1, 2])`. Generic sınıfta da böyledir: `new Box(7)` bir `Box<int>` olur. İsterseniz tipi yine kendiniz yazabilirsiniz: `new Box<int>(7)`.

## Kısıtlar

Yalın bir `T` hakkında bir şey bilinmez, bu yüzden iki `T` karşılaştırılamaz. **Kısıt**, `T`'nin ne yapabilmesi gerektiğini söyler:

| Kısıt | İzin verdiği | Tipler |
|---|---|---|
| `Equatable` | `==`, `!=` | sayılar, metin, `bool`, enum'lar |
| `Comparable` | `<`, `>` ve eşitlik | sayılar, metin |

```saqut title="constraint.sqt"
T largest<T : Comparable>(items : T[]) {
    let best : T = items[0];
    for (const item : T in items) {
        if (item > best) {
            best = item;
        }
    }
    return best;
}

int main() {
    let numbers : int[] = [3, 9, 4];
    let words : string[] = ["pear", "apple"];
    print(largest(numbers));
    print(largest(words));
    return 0;
}
```

```text output
9
pear
```

## Generic tipler

```saqut title="types.sqt"
struct Pair<A, B> {
    first : A;
    second : B;
}

class Box<T> {
    private value : T;

    Box(value : T) {
        this.value = value;
    }

    public T get() {
        return this.value;
    }
}

int main() {
    let p : Pair<string, int> = {first = "age", second = 30};
    let b : Box<int> = new Box(7);
    print(p.first);
    print(p.second);
    print(b.get());
    return 0;
}
```

```text output
age
30
7
```

## Sık yapılan yanlış

```saqut title="noconstraint.sqt"
bool same<T>(a : T, b : T) {
    return a == b;
}

int main() {
    print(same(1, 2).toString());
    return 0;
}
```

```text error
noconstraint.sqt:2:12: error: operator `==` cannot be applied to T [InvalidOperandType]
hint: declare `T : Equatable`
```

## Alıştırma

Karşılaştırılabilen herhangi bir tip için, bir dizide verilen değere eşit kaç eleman olduğunu sayın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
int countEqual<T : Equatable>(items : T[], wanted : T) {
    let found : int = 0;
    for (const item : T in items) {
        if (item == wanted) {
            found += 1;
        }
    }
    return found;
}

int main() {
    let numbers : int[] = [1, 2, 1];
    let words : string[] = ["a", "b"];
    print(countEqual(numbers, 1));
    print(countEqual(words, "c"));
    return 0;
}
```

```text output
2
0
```

</details>

Sırada: [modüller](/tr/modules/).
