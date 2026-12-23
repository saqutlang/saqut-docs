---
title: "Hız Karşılaştırması"
description: "saQut, C++, Rust, Go ve Java ile yazılmış on küçük program: her biri ne kadar hızlı, nasıl ölçüldü ve kodları."
---

Aynı on program saQut 2, saQut 1, C++, Rust, Go ve Java ile yazıldı ve aynı bilgisayarda çalıştırıldı. Bu sayfada sonuçlar, nasıl ölçüldükleri ve programların kendisi var.

## Sonuçlar

Hız, C++ = %100. Büyük değer daha hızlıdır: %50 C++'ın yarı hızı, %200 iki katı demektir.

<div class="numbers">

| Program | C++ | Rust | Go | Java | saQut v2 | v1 JIT | v1 VM |
|---|---:|---:|---:|---:|---:|---:|---:|
| [fib](#fib-özyinelemeli-fibonacci) | %100 | %105 | %71 | %85 | %102 | %11 | %1,5 |
| [collatz](#collatz-en-uzun-collatz-zinciri) | %100 | %107 | %51 | %47 | %105 | %8,7 | %1,0 |
| [nqueens](#nqueens-n-vezir) | %100 | %98 | %100 | %97 | %78 | %35 | %3,9 |
| [mandelbrot](#mandelbrot-mandelbrot-kümesi) | %100 | %100 | %92 | %97 | %94 | %90 | %2,2 |
| [nbody](#nbody-beş-gök-cismi) | %100 | %137 | %70 | %67 | %56 | %4,6 | %1,1 |
| [matmul](#matmul-matris-çarpımı) | %100 | %99 | %22 | %84 | %17 | %1,4 | %0,2 |
| [sieve](#sieve-eratosthenes-eleği) | %100 | %84 | %81 | %68 | %73 | %7,6 | %1,6 |
| [mergesort](#mergesort-birleştirmeli-sıralama) | %100 | %93 | %86 | %87 | %74 | %14 | %2,2 |
| [hashmap](#hashmap-hash-tablosu) | %100 | %104 | %102 | %92 | %90 | %11 | %4,4 |
| [binarytrees](#binarytrees-i̇kili-ağaçlar) | %100 | %79 | %178 | %636 | %157 | %15 | %9,0 |

</div>

On programın ortalamasında (geometrik ortalama) saQut 2, C++'ın 1,34 katı sürer; Go 1,32, Java 1,03, Rust 1,01 katı. saQut 2, saQut 1'in JIT'inden 6,6 kat, VM'inden 42 kat hızlıdır; en büyük fark `collatz`'dadır: VM'den 109 kat hızlı.

On küçük program bir dilin tamamını anlatmaz. saQut 2'nin bugün nerede güçlü olduğunu (fonksiyon çağrısı, tam sayı hesabı, çok sayıda küçük nesne) ve nerede geride kaldığını (dizi üzerinde dönen döngüler, en çok da `matmul`) gösterir. saQut 2 beta aşamasındadır, bu sayılar değişecektir.

`v1`, saQut 1'dir; bir programı iki yolla çalıştırabiliyordu: çalışırken derleyerek (JIT) ve adım adım yorumlayarak (VM).

## Bilgisayar

| | |
|---|---|
| İşlemci | Intel Core i5-10200H, 2,40 GHz, 4 çekirdek, 8 iş parçacığı |
| Önbellek | 8 MB L3 |
| Bellek | 16 GB |
| Sistem | Linux 7.3.9 (Manjaro), x86-64 |
| Tarih | 23 Aralık 2026 |

## Sürümler ve ayarlar

| Dil | Sürüm | Nasıl derlendi |
|---|---|---|
| C++ | clang 23.1.7 | `clang++ -std=c++20 -O3 -march=native -ffp-contract=off` |
| Rust | rustc 1.98.1 | `rustc -C opt-level=3 -C target-cpu=native -C codegen-units=1` |
| Go | 1.27.5 | `GOAMD64=v3 go build` |
| Java | OpenJDK 27.0.1.1 | `java -Xshare:auto` |
| saQut 2 | 2.0.0-alpha | `saqut run` (varsayılan `-O3`) |
| saQut 1 | 1.0.0 | `saqut run --jit` ve `saqut run` |

C++ için clang seçildi, çünkü saQut 2 ve Rust da LLVM kullanır. `-ffp-contract=off`, C++'ın çarpma ile toplamayı birleştirmesini önler; birleştirseydi `double` sonuçları değişirdi.

## Nasıl ölçüldü

- Her program işini 7 tur yapar. İlk 2 tur ısınma sayılıp atılır, kalan 5 turun ortadaki değeri alınır.
- Her program 3 kez başlatıldı ve ortadaki sonuç alındı; saQut 1 VM bir kez başlatıldı.
- **Başlangıç süreye dahil değildir.** saQut 2, her `saqut run`'da programı derler; bu, verinin hazırlanmasıyla birlikte burada 62–178 ms, Java'da 30–122 ms sürdü. C++, Rust ve Go önceden derlenir.
- Bütün dillerde algoritma ve veri aynıdır; her turda aynı sonucu vermek zorundadırlar.
- Her şey tek thread'de çalışır. `unsafe` kod, elle yazılmış SIMD, hazır sıralama ya da hazır hash tablosu yoktur.
- saQut, Rust, Go ve Java dizi indekslerini denetler. C++ denetlemez.
- Ölçüm, öteki programların yarım çekirdekten az kullanmasını bekledi. Bu sınırı yalnız saQut 1 VM'deki `fib` aştı.

Programların bütün dillerdeki hâli, ölçümü yapan betik ve ham sonuçlar [GitHub'daki `benchmark` klasöründedir](https://github.com/saqutlang/saqut/tree/v2/benchmark); ölçümü kendi bilgisayarınızda tekrarlayabilirsiniz.

Aşağıdaki programlar saQut 2 sürümleridir; tek tur çalışırlar ve süreyi ölçen satırlar çıkarılmıştır.

## fib: Özyinelemeli Fibonacci

`fib(35)` değerini, kendini yaklaşık 30 milyon kez çağıran bir fonksiyonla hesaplar. Başka iş neredeyse yoktur; ölçülen şey bir fonksiyon çağrısının bedelidir.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 30,2 | %100 |
| Rust | 28,8 | %105 |
| Go | 42,6 | %71 |
| Java | 35,5 | %85 |
| saQut v2 | 29,7 | %102 |
| saQut v1 (JIT) | 276 | %11 |
| saQut v1 (VM) | 2003 | %1,5 |

</div>

saQut burada C++ ve Rust ile aynı düzeydedir.

```saqut title="fib.sqt"
int fib(n : int) {
    if (n < 2) {
        return n;
    }
    return fib(n - 1) + fib(n - 2);
}

int main() {
    print(fib(35));
    return 0;
}
```

```text output
9227465
```

## collatz: En uzun Collatz zinciri

Çift sayı ikiye bölünür, tek sayı üçle çarpılıp bir eklenir; 1 olana kadar sürer. Program 300.000 başlangıç sayısı içinde en uzun zinciri bulur. 64 bit tam sayı kullanır, dizi kullanmaz.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 38,0 | %100 |
| Rust | 35,6 | %107 |
| Go | 74,7 | %51 |
| Java | 81,2 | %47 |
| saQut v2 | 36,2 | %105 |
| saQut v1 (JIT) | 437 | %8,7 |
| saQut v1 (VM) | 3937 | %1,0 |

</div>

saQut C++ ve Rust ile aynı düzeyde, Go ve Java'dan yaklaşık iki kat hızlıdır.

```saqut title="collatz.sqt"
int collatz(first : int, count : int) {
    let best : int = 0;
    let bestLength : int = 0;
    for (let i : int = 0; i < count; i += 1) {
        let n : long = (first + i) as long;
        let length : int = 1;
        while (n != 1) {
            if (n % 2 == 0) {
                n = n / 2;
            } else {
                n = 3 * n + 1;
            }
            length = length + 1;
        }
        if (length > bestLength) {
            bestLength = length;
            best = first + i;
        }
    }
    return best * 31 + bestLength;
}

int main() {
    print(collatz(1, 300000));
    return 0;
}
```

```text output
7150004
```

## nqueens: N vezir

13 x 13'lük tahtaya 13 vezirin birbirini tehdit etmeden kaç biçimde konabileceğini sayar. Dolu sütunlar ve çaprazlar üç sayının bitlerinde tutulur.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 31,1 | %100 |
| Rust | 31,7 | %98 |
| Go | 31,3 | %100 |
| Java | 32,0 | %97 |
| saQut v2 | 40,0 | %78 |
| saQut v1 (JIT) | 88,0 | %35 |
| saQut v1 (VM) | 808 | %3,9 |

</div>

C++, Rust, Go ve Java burada eşittir, saQut geridedir. saQut her çağrıda ve döngünün her adımında sıranın başka bir [green thread](/tr/threads/)'e geçip geçmeyeceğini denetler; neden bu olabilir, ama ayrıca ölçülmedi.

```saqut title="nqueens.sqt"
int solve(all : int, columns : int, left : int, right : int) {
    if (columns == all) {
        return 1;
    }
    let count : int = 0;
    let free : int = all & ~(columns | left | right);
    while (free != 0) {
        let bit : int = free & (-free);
        free = free - bit;
        count = count + solve(all, columns | bit, (left | bit) << 1, (right | bit) >> 1);
    }
    return count;
}

int main() {
    print(solve((1 << 13) - 1, 0, 0, 0));
    return 0;
}
```

```text output
73712
```

## mandelbrot: Mandelbrot kümesi

512 x 512'lik bir resmin her noktasının Mandelbrot kümesinde olup olmadığına, nokta başına en çok 256 adımda karar verir. Yalnız `double` hesabı vardır, dizi yoktur.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 58,7 | %100 |
| Rust | 58,9 | %100 |
| Go | 64,0 | %92 |
| Java | 60,8 | %97 |
| saQut v2 | 62,3 | %94 |
| saQut v1 (JIT) | 65,0 | %90 |
| saQut v1 (VM) | 2723 | %2,2 |

</div>

Makine koduna derlenen bütün diller birbirine yakındır.

```saqut title="mandelbrot.sqt"
int mandelbrot(size : int, limit : int, shift : double) {
    let total : int = 0;
    for (let py : int = 0; py < size; py += 1) {
        let cy : double = (py as double) * 2.0 / (size as double) - 1.0;
        for (let px : int = 0; px < size; px += 1) {
            let cx : double = (px as double) * 3.0 / (size as double) - 2.0 + shift;
            let x : double = 0.0;
            let y : double = 0.0;
            let step : int = 0;
            while (step < limit && x * x + y * y <= 4.0) {
                let next : double = x * x - y * y + cx;
                y = 2.0 * x * y + cy;
                x = next;
                step = step + 1;
            }
            total = total + step;
        }
    }
    return total;
}

int main() {
    print(mandelbrot(512, 256, 0.0));
    return 0;
}
```

```text output
18405566
```

## nbody: Beş gök cismi

Güneş'i ve dört gezegeni yerçekimi altında 500.000 adım ilerletir. Beş nesnenin alanları sürekli okunup yazılır.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 28,0 | %100 |
| Rust | 20,5 | %137 |
| Go | 40,2 | %70 |
| Java | 42,0 | %67 |
| saQut v2 | 49,6 | %56 |
| saQut v1 (JIT) | 603 | %4,6 |
| saQut v1 (VM) | 2549 | %1,1 |

</div>

saQut C++'ın yaklaşık 1,8 katı sürer. Nedeni henüz incelenmedi.

```saqut title="nbody.sqt"
import { sqrt } from "math";

struct Body {
    x : double;
    y : double;
    z : double;
    vx : double;
    vy : double;
    vz : double;
    mass : double;
}

void advance(bodies : Body[], steps : int) {
    for (let step : int = 0; step < steps; step += 1) {
        for (let i : int = 0; i < 5; i += 1) {
            let a : Body = bodies[i];
            for (let j : int = i + 1; j < 5; j += 1) {
                let b : Body = bodies[j];
                let dx : double = a.x - b.x;
                let dy : double = a.y - b.y;
                let dz : double = a.z - b.z;
                let square : double = dx * dx + dy * dy + dz * dz;
                let pull : double = 0.01 / (square * sqrt(square));
                a.vx = a.vx - dx * b.mass * pull;
                a.vy = a.vy - dy * b.mass * pull;
                a.vz = a.vz - dz * b.mass * pull;
                b.vx = b.vx + dx * a.mass * pull;
                b.vy = b.vy + dy * a.mass * pull;
                b.vz = b.vz + dz * a.mass * pull;
            }
        }
        for (let i : int = 0; i < 5; i += 1) {
            let a : Body = bodies[i];
            a.x = a.x + 0.01 * a.vx;
            a.y = a.y + 0.01 * a.vy;
            a.z = a.z + 0.01 * a.vz;
        }
    }
}

double positions(bodies : Body[]) {
    let sum : double = 0.0;
    for (let i : int = 0; i < 5; i += 1) {
        let a : Body = bodies[i];
        sum = sum + a.x + a.y + a.z;
    }
    return sum;
}

int simulate(bodies : Body[], steps : int) {
    advance(bodies, steps);
    return (positions(bodies) * 1000000.0) as int;
}

int main() {
    let bodies : Body[] = [
        {x = 0.0, y = 0.0, z = 0.0, vx = 0.0, vy = 0.0, vz = 0.0, mass = 39.47841760435743},
        {x = 4.84143144246472090, y = -1.16032004402742839, z = -0.103622044471123109, vx = 0.606326392995832, vy = 2.81198684491626, vz = -0.02521836165988763, mass = 0.03769367487038949},
        {x = 8.34336671824457987, y = 4.12479856412430479, z = -0.403523417114321381, vx = -1.0107743461787924, vy = 1.8256623712304119, vz = 0.008415761376584154, mass = 0.011286326131968767},
        {x = 12.8943695621391310, y = -15.1111514016986312, z = -0.223307578892655734, vx = 1.0827910064415354, vy = 0.8687130181696082, vz = -0.010832637401363636, mass = 0.0017237240570597112},
        {x = 15.3796971148509165, y = -25.9193146099879641, z = 0.179258772950371181, vx = 0.979090732243898, vy = 0.5946989986476762, vz = -0.034755955504078104, mass = 0.0020336868699246304}
    ];
    print(simulate(bodies, 500000));
    return 0;
}
```

```text output
124148440
```

## matmul: Matris çarpımı

İki 400 x 400 `double` matrisini çarpar. İç döngü belleği sırayla gezer; bu, birkaç sayıyı aynı anda işleyen komutlara (SIMD) uygundur.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 11,1 | %100 |
| Rust | 11,3 | %99 |
| Go | 50,8 | %22 |
| Java | 13,3 | %84 |
| saQut v2 | 67,3 | %17 |
| saQut v1 (JIT) | 786 | %1,4 |
| saQut v1 (VM) | 6301 | %0,2 |

</div>

saQut'un en zayıf sonucu budur: C++'tan yaklaşık altı kat yavaştır. saQut iç döngünün her adımında iki indeksi de denetler, bu yüzden derleyici SIMD kullanmaz. Rust ve Java da indeksleri denetler ama hızlı kalır; yani bu düzeltilebilir.

```saqut title="matmul.sqt"
double[] matrix(n : int, step : int) {
    let m : double[] = double.create(n * n);
    for (let i : int = 0; i < n * n; i += 1) {
        m[i] = ((i * step % 10) as double) * 0.5;
    }
    return m;
}

int multiply(a : double[], b : double[], n : int) {
    let c : double[] = double.create(n * n);
    for (let i : int = 0; i < n; i += 1) {
        for (let k : int = 0; k < n; k += 1) {
            let factor : double = a[i * n + k];
            for (let j : int = 0; j < n; j += 1) {
                c[i * n + j] = c[i * n + j] + factor * b[k * n + j];
            }
        }
    }
    let sum : double = 0.0;
    for (let i : int = 0; i < n * n; i += 1) {
        sum = sum + c[i];
    }
    return sum as int;
}

int main() {
    let n : int = 400;
    let a : double[] = matrix(n, 7);
    let b : double[] = matrix(n, 3);
    print(multiply(a, b, n));
    return 0;
}
```

```text output
324000000
```

## sieve: Eratosthenes eleği

10 milyona kadar olan asal sayıları, 10 milyon `bool`'luk bir dizide katları eleyerek bulur. Dizi işlemcinin önbelleğinden büyüktür; ölçülen şey belleğe yazmaktır.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 30,9 | %100 |
| Rust | 36,7 | %84 |
| Go | 38,1 | %81 |
| Java | 45,3 | %68 |
| saQut v2 | 42,3 | %73 |
| saQut v1 (JIT) | 406 | %7,6 |
| saQut v1 (VM) | 1886 | %1,6 |

</div>

C++, Rust ve Java'nın sayıları koşular arasında %10'dan fazla oynadı; küçük farklar burada pek bir şey söylemez.

```saqut title="sieve.sqt"
int sieve(limit : int) {
    let prime : bool[] = bool.create(limit + 1, true);
    for (let i : int = 2; i * i <= limit; i += 1) {
        if (prime[i]) {
            for (let j : int = i * i; j <= limit; j += i) {
                prime[j] = false;
            }
        }
    }
    let count : int = 0;
    let last : int = 0;
    for (let i : int = 2; i <= limit; i += 1) {
        if (prime[i]) {
            count = count + 1;
            last = i;
        }
    }
    return count * 31 + last;
}

int main() {
    print(sieve(10000000));
    return 0;
}
```

```text output
30601940
```

## mergesort: Birleştirmeli sıralama

Bir milyon rastgele `int`'i elle yazılmış birleştirmeli sıralamayla sıralar. İşlemci karşılaştırmaların sonucunu önceden tahmin edemez.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 87,7 | %100 |
| Rust | 94,7 | %93 |
| Go | 102 | %86 |
| Java | 100 | %87 |
| saQut v2 | 119 | %74 |
| saQut v1 (JIT) | 614 | %14 |
| saQut v1 (VM) | 4014 | %2,2 |

</div>

Hazır `sort` fonksiyonları kullanılmadı; o zaman kütüphaneler karşılaştırılırdı.

```saqut title="mergesort.sqt"
int[] randomValues(seed : long, count : int) {
    let values : int[] = int.create(count);
    let x : long = seed;
    for (let i : int = 0; i < count; i += 1) {
        x = x * 48271 % 2147483647;
        values[i] = x as int;
    }
    return values;
}

void sortRange(values : int[], temp : int[], low : int, high : int) {
    if (high - low < 2) {
        return;
    }
    let middle : int = low + (high - low) / 2;
    sortRange(values, temp, low, middle);
    sortRange(values, temp, middle, high);
    let left : int = low;
    let right : int = middle;
    for (let k : int = low; k < high; k += 1) {
        if (left < middle && (right >= high || values[left] <= values[right])) {
            temp[k] = values[left];
            left = left + 1;
        } else {
            temp[k] = values[right];
            right = right + 1;
        }
    }
    for (let k : int = low; k < high; k += 1) {
        values[k] = temp[k];
    }
}

int mergeSort(values : int[], count : int) {
    let temp : int[] = int.create(count);
    sortRange(values, temp, 0, count);
    let hash : int = 0;
    for (let i : int = 0; i < count; i += 1000) {
        hash = hash * 31 + values[i];
    }
    return hash;
}

int main() {
    let values : int[] = randomValues(1, 1000000);
    print(mergeSort(values, 1000000));
    return 0;
}
```

```text output
-1486429356
```

## hashmap: Hash tablosu

2 milyon rastgele anahtarı elle yazılmış bir hash tablosuna koyar ve 2 milyon anahtar arar. Bellek rastgele sırayla okunur; sürenin çoğunu belleğin hızı belirler.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 73,9 | %100 |
| Rust | 71,4 | %104 |
| Go | 72,4 | %102 |
| Java | 80,4 | %92 |
| saQut v2 | 82,4 | %90 |
| saQut v1 (JIT) | 673 | %11 |
| saQut v1 (VM) | 1698 | %4,4 |

</div>

Diller birbirine yakındır. C++, Go ve saQut 2'nin sayıları koşular arasında %10'dan fazla oynadı.

```saqut title="hashmap.sqt"
int[] randomValues(seed : long, count : int) {
    let values : int[] = int.create(count);
    let x : long = seed;
    for (let i : int = 0; i < count; i += 1) {
        x = x * 48271 % 2147483647;
        values[i] = ((x % 4000000) as int) + 1;
    }
    return values;
}

int findSlot(table : int[], key : int, mask : int) {
    let slot : int = (key * -1640531527) & mask;
    while (table[slot] != 0 && table[slot] != key) {
        slot = (slot + 1) & mask;
    }
    return slot;
}

int countKeys(keys : int[], count : int) {
    let mask : int = 4194304 - 1;
    let table : int[] = int.create(mask + 1);
    let counts : int[] = int.create(mask + 1);
    let distinct : int = 0;
    for (let i : int = 0; i < count; i += 1) {
        let slot : int = findSlot(table, keys[i], mask);
        if (table[slot] == 0) {
            table[slot] = keys[i];
            distinct = distinct + 1;
        }
        counts[slot] = counts[slot] + 1;
    }
    let hits : int = 0;
    for (let i : int = 0; i < count; i += 1) {
        let slot : int = findSlot(table, keys[i] + (i & 1), mask);
        hits = hits + counts[slot];
    }
    return distinct * 31 + hits;
}

int main() {
    let keys : int[] = randomValues(1, 2000000);
    print(countKeys(keys, 2000000));
    return 0;
}
```

```text output
50817146
```

## binarytrees: İkili ağaçlar

20 ağaç kurar, düğümlerini sayar ve bırakır: 2,6 milyon küçük nesne.

<div class="numbers">

| Dil | Süre (ms) | Hız |
|---|---:|---:|
| C++ | 87,6 | %100 |
| Rust | 110 | %79 |
| Go | 49,3 | %178 |
| Java | 13,8 | %636 |
| saQut v2 | 55,9 | %157 |
| saQut v1 (JIT) | 597 | %15 |
| saQut v1 (VM) | 978 | %9,0 |

</div>

saQut burada C++ ve Rust'tan hızlıdır; o ikisi olağan araçlarıyla, `std::unique_ptr` ve `Box` ile yazıldı. Java açık ara öndedir: çöp toplayıcısı kısa ömürlü çok sayıda nesneyi ucuza getirir, karşılığını bellekle öder (saQut'un 78, C++'ın 8 MB'ına karşılık 154 MB).

```saqut title="binarytrees.sqt"
class Node {
    public left : opt<Node> = null;
    public right : opt<Node> = null;
}

Node build(depth : int) {
    let node : Node = new Node();
    if (depth > 0) {
        node.left = build(depth - 1);
        node.right = build(depth - 1);
    }
    return node;
}

int count(node : Node) {
    let left : Node = node.left else { return 1; };
    let right : Node = node.right else { return 1; };
    return 1 + count(left) + count(right);
}

int run(depth : int, trees : int) {
    let total : int = 0;
    for (let i : int = 0; i < trees; i += 1) {
        let tree : Node = build(depth);
        total = total + count(tree);
    }
    return total;
}

int main() {
    print(run(16, 20));
    return 0;
}
```

```text output
2621420
```
