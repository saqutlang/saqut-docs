---
title: "Benchmarks"
description: "Ten small programs in saQut, C++, Rust, Go and Java: how fast each one runs, how it was measured, and the code."
---

The same ten programs were written in saQut 2, saQut 1, C++, Rust, Go and Java and run on the same computer. This page shows the results, how they were measured, and each program.

## Results

Speed, C++ = 100%. A larger number is faster: 50% is half the speed of C++, 200% is twice the speed.

<div class="numbers">

| Program | C++ | Rust | Go | Java | saQut v2 | v1 JIT | v1 VM |
|---|---:|---:|---:|---:|---:|---:|---:|
| [fib](#fib-recursive-fibonacci) | 100% | 105% | 71% | 85% | 102% | 11% | 1.5% |
| [collatz](#collatz-longest-collatz-chain) | 100% | 107% | 51% | 47% | 105% | 8.7% | 1.0% |
| [nqueens](#nqueens-n-queens) | 100% | 98% | 100% | 97% | 78% | 35% | 3.9% |
| [mandelbrot](#mandelbrot-mandelbrot-set) | 100% | 100% | 92% | 97% | 94% | 90% | 2.2% |
| [nbody](#nbody-five-bodies) | 100% | 137% | 70% | 67% | 56% | 4.6% | 1.1% |
| [matmul](#matmul-matrix-multiplication) | 100% | 99% | 22% | 84% | 17% | 1.4% | 0.2% |
| [sieve](#sieve-sieve-of-eratosthenes) | 100% | 84% | 81% | 68% | 73% | 7.6% | 1.6% |
| [mergesort](#mergesort-merge-sort) | 100% | 93% | 86% | 87% | 74% | 14% | 2.2% |
| [hashmap](#hashmap-hash-table) | 100% | 104% | 102% | 92% | 90% | 11% | 4.4% |
| [binarytrees](#binarytrees-binary-trees) | 100% | 79% | 178% | 636% | 157% | 15% | 9.0% |

</div>

Averaged over the ten programs (geometric mean), saQut 2 takes 1.34 times as long as C++, Go 1.32, Java 1.03 and Rust 1.01. saQut 2 is 6.6 times faster than the JIT of saQut 1 and 42 times faster than its VM; the largest difference is `collatz`, 109 times faster than the VM.

Ten small programs do not describe a whole language. They show where saQut 2 is strong today (function calls, integer arithmetic, many small objects) and where it is behind (loops over arrays, above all `matmul`). saQut 2 is in beta and these numbers will change.

`v1` is saQut 1, which had two ways to run a program: compiled while running (JIT) and step by step (VM).

## The computer

| | |
|---|---|
| Processor | Intel Core i5-10200H, 2.40 GHz, 4 cores, 8 threads |
| Cache | 8 MB L3 |
| Memory | 16 GB |
| System | Linux 7.3.9 (Manjaro), x86-64 |
| Date | 23 December 2026 |

## Versions and settings

| Language | Version | How it was compiled |
|---|---|---|
| C++ | clang 23.1.7 | `clang++ -std=c++20 -O3 -march=native -ffp-contract=off` |
| Rust | rustc 1.98.1 | `rustc -C opt-level=3 -C target-cpu=native -C codegen-units=1` |
| Go | 1.27.5 | `GOAMD64=v3 go build` |
| Java | OpenJDK 27.0.1.1 | `java -Xshare:auto` |
| saQut 2 | 2.0.0-alpha | `saqut run` (`-O3` is the default) |
| saQut 1 | 1.0.0 | `saqut run --jit` and `saqut run` |

clang was chosen for C++ because saQut 2 and Rust also use LLVM. `-ffp-contract=off` keeps C++ from joining a multiplication and an addition, which would change the `double` results.

## How it was measured

- Each program does its work 7 times. The first 2 rounds are dropped as warm-up, and the middle value of the other 5 counts.
- Each program was started 3 times and the middle result was taken; the saQut 1 VM was started once.
- **Starting is not part of the time.** saQut 2 compiles the program at each `saqut run`; with the preparation of the data that took 62 to 178 ms here, and 30 to 122 ms in Java. C++, Rust and Go are compiled beforehand.
- All languages use the same algorithm and the same data, and must give the same result in every round.
- Everything runs on one thread, without `unsafe` code, hand-written SIMD or ready-made sorting and hash tables.
- saQut, Rust, Go and Java check array indexes. C++ does not.
- The measurement waited until other programs used less than half a core. Only `fib` on the saQut 1 VM went over that limit.

The programs in all languages, the script that measures them and the raw results are in the [`benchmark` folder on GitHub](https://github.com/saqutlang/saqut/tree/v2/benchmark), so you can repeat the measurement on your own computer.

The programs below are the saQut 2 versions with one round and without the lines that measure the time.

## fib: Recursive Fibonacci

Computes `fib(35)` with a function that calls itself about 30 million times. There is almost no other work, so this measures what a function call costs.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 30.2 | 100% |
| Rust | 28.8 | 105% |
| Go | 42.6 | 71% |
| Java | 35.5 | 85% |
| saQut v2 | 29.7 | 102% |
| saQut v1 (JIT) | 276 | 11% |
| saQut v1 (VM) | 2003 | 1.5% |

</div>

saQut is level with C++ and Rust here.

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

## collatz: Longest Collatz chain

An even number is halved, an odd one is tripled and increased by one, until 1 is reached. The program finds the longest chain among 300,000 starting numbers. It uses 64 bit integers and no arrays.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 38.0 | 100% |
| Rust | 35.6 | 107% |
| Go | 74.7 | 51% |
| Java | 81.2 | 47% |
| saQut v2 | 36.2 | 105% |
| saQut v1 (JIT) | 437 | 8.7% |
| saQut v1 (VM) | 3937 | 1.0% |

</div>

saQut is level with C++ and Rust, and about twice as fast as Go and Java.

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

## nqueens: N queens

Counts the ways to place 13 queens on a 13 x 13 board so that none attacks another. The occupied columns and diagonals are the bits of three numbers.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 31.1 | 100% |
| Rust | 31.7 | 98% |
| Go | 31.3 | 100% |
| Java | 32.0 | 97% |
| saQut v2 | 40.0 | 78% |
| saQut v1 (JIT) | 88.0 | 35% |
| saQut v1 (VM) | 808 | 3.9% |

</div>

C++, Rust, Go and Java are equal here and saQut is behind. saQut checks in every call and every step of the loop whether another [green thread](/threads/) should get its turn; that may be the reason, but it was not measured separately.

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

## mandelbrot: Mandelbrot set

Decides for each point of a 512 x 512 picture whether it belongs to the Mandelbrot set, with at most 256 steps per point. Only `double` arithmetic, no arrays.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 58.7 | 100% |
| Rust | 58.9 | 100% |
| Go | 64.0 | 92% |
| Java | 60.8 | 97% |
| saQut v2 | 62.3 | 94% |
| saQut v1 (JIT) | 65.0 | 90% |
| saQut v1 (VM) | 2723 | 2.2% |

</div>

All compiled languages are close to each other.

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

## nbody: Five bodies

Moves the Sun and four planets 500,000 steps under gravity. The fields of five objects are read and written all the time.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 28.0 | 100% |
| Rust | 20.5 | 137% |
| Go | 40.2 | 70% |
| Java | 42.0 | 67% |
| saQut v2 | 49.6 | 56% |
| saQut v1 (JIT) | 603 | 4.6% |
| saQut v1 (VM) | 2549 | 1.1% |

</div>

saQut takes about 1.8 times as long as C++. The reason has not been examined yet.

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

## matmul: Matrix multiplication

Multiplies two 400 x 400 matrices of `double`. The inner loop walks through memory in order, which suits instructions that handle several numbers at once (SIMD).

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 11.1 | 100% |
| Rust | 11.3 | 99% |
| Go | 50.8 | 22% |
| Java | 13.3 | 84% |
| saQut v2 | 67.3 | 17% |
| saQut v1 (JIT) | 786 | 1.4% |
| saQut v1 (VM) | 6301 | 0.2% |

</div>

This is the weakest result of saQut: about six times slower than C++. In the inner loop saQut checks both indexes in every step, and because of that the compiler does not use SIMD. Rust and Java check indexes too and stay fast, so this can be improved.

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

## sieve: Sieve of Eratosthenes

Finds the primes up to 10 million by crossing out multiples in an array of 10 million `bool` values. The array is larger than the cache of the processor, so this measures writing to memory.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 30.9 | 100% |
| Rust | 36.7 | 84% |
| Go | 38.1 | 81% |
| Java | 45.3 | 68% |
| saQut v2 | 42.3 | 73% |
| saQut v1 (JIT) | 406 | 7.6% |
| saQut v1 (VM) | 1886 | 1.6% |

</div>

The C++, Rust and Java numbers moved by more than 10% between runs, so small differences mean little here.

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

## mergesort: Merge sort

Sorts one million random `int` values with a merge sort written by hand. The processor cannot guess the results of the comparisons.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 87.7 | 100% |
| Rust | 94.7 | 93% |
| Go | 102 | 86% |
| Java | 100 | 87% |
| saQut v2 | 119 | 74% |
| saQut v1 (JIT) | 614 | 14% |
| saQut v1 (VM) | 4014 | 2.2% |

</div>

The ready made `sort` functions were not used, because that would compare libraries.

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

## hashmap: Hash table

Puts 2 million random keys into a hash table written by hand and looks 2 million up. Memory is read in random order, so the speed of the memory decides most of the time.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 73.9 | 100% |
| Rust | 71.4 | 104% |
| Go | 72.4 | 102% |
| Java | 80.4 | 92% |
| saQut v2 | 82.4 | 90% |
| saQut v1 (JIT) | 673 | 11% |
| saQut v1 (VM) | 1698 | 4.4% |

</div>

The languages are close to each other. The C++, Go and saQut 2 numbers moved by more than 10% between runs.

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

## binarytrees: Binary trees

Builds 20 trees, counts their nodes and releases them: 2.6 million small objects.

<div class="numbers">

| Language | Time (ms) | Speed |
|---|---:|---:|
| C++ | 87.6 | 100% |
| Rust | 110 | 79% |
| Go | 49.3 | 178% |
| Java | 13.8 | 636% |
| saQut v2 | 55.9 | 157% |
| saQut v1 (JIT) | 597 | 15% |
| saQut v1 (VM) | 978 | 9.0% |

</div>

saQut is faster than C++ and Rust here; those two were written with their usual tools, `std::unique_ptr` and `Box`. Java is far ahead: its garbage collector makes many short-lived objects cheap, at the price of memory (154 MB against 78 MB for saQut and 8 MB for C++).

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
