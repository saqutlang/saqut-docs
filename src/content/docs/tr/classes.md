---
title: "Sınıflar ve Interface"
description: "Sınıf, veriyi onun üzerinde çalışan fonksiyonlarla bir arada tutar."
---

**Sınıf**, veriyi onun üzerinde çalışan fonksiyonlarla bir arada tutar. Bu fonksiyonlara **metot**, sınıftan kurulan değere **nesne** denir.

```saqut title="first.sqt"
class Counter {
    private value : int = 0;

    public void add() {
        this.value += 1;
    }

    public int get() {
        return this.value;
    }
}

int main() {
    let c : Counter = new Counter();
    c.add();
    c.add();
    print(c.get());
    return 0;
}
```

```text output
2
```

## Satır satır

- `private value : int = 0;` yalnız sınıfın kendisinin kullanabildiği alandır. `0` başlangıç değeridir.
- `public` üyeler dışarıdan kullanılabilir.
- `this`, metodun çağrıldığı nesnedir; alan her zaman `this.value` diye yazılır.
- `new Counter()` bir nesne kurar.

## Yapıcı

**Yapıcı**, sınıfla aynı adı taşır ve sonuç tipi yoktur. `new` ile çalışır ve her alana değer vermek zorundadır.

```saqut title="ctor.sqt"
class Account {
    public owner : string;
    private balance : int;

    Account(owner : string, balance : int) {
        this.owner = owner;
        this.balance = balance;
    }

    public bool withdraw(amount : int) {
        if (amount > this.balance) {
            return false;
        }
        this.balance -= amount;
        return true;
    }

    public int left() {
        return this.balance;
    }
}

int main() {
    let a : Account = new Account("Ada", 100);
    print(a.withdraw(30).toString());
    print(a.withdraw(500).toString());
    print(a.left());
    return 0;
}
```

```text output
true
false
70
```

## Kalıtım

`extends`, başka bir sınıfın her şeyine sahip olan ve üstüne ekleyebilen bir sınıf kurar. `super(...)` üst sınıfın yapıcısını çağırır. Bir metot ancak üst sınıf `virtual`, alt sınıf `override` yazmışsa değiştirilebilir. `protected` üyeler alt sınıflara görünür. Bir sınıf tek bir sınıftan türer.

```saqut title="inherit.sqt"
class Animal {
    protected name : string;

    Animal(name : string) {
        this.name = name;
    }

    public virtual string sound() {
        return "...";
    }

    public string speak() {
        return this.name + " says " + this.sound();
    }
}

class Dog extends Animal {
    Dog(name : string) {
        super(name);
    }

    public override string sound() {
        return "woof";
    }
}

int main() {
    let a : Animal = new Dog("Rex");
    print(a.speak());
    return 0;
}
```

```text output
Rex says woof
```

## Interface

**Interface**, gövdesiz metot listesidir. Onu `implements` eden sınıf bu metotlara sahip olacağına söz verir; böylece farklı sınıflar aynı biçimde kullanılır:

```saqut title="interface.sqt"
interface Shape {
    double area();
}

class Square implements Shape {
    private side : double;

    Square(side : double) {
        this.side = side;
    }

    public double area() {
        return this.side * this.side;
    }
}

class Circle implements Shape {
    private radius : double;

    Circle(radius : double) {
        this.radius = radius;
    }

    public double area() {
        return 3.14 * this.radius * this.radius;
    }
}

int main() {
    let shapes : Shape[] = [new Square(2.0), new Circle(1.0)];
    for (const s : Shape in shapes) {
        print(s.area().toString());
    }
    return 0;
}
```

```text output
4
3.14
```

## Sık yapılan yanlışlar

```saqut title="private.sqt"
class Counter {
    private value : int = 0;
}

int main() {
    let c : Counter = new Counter();
    print(c.value);
    return 0;
}
```

```text error
private.sqt:7:11: error: `value` is private to `Counter` [InvalidOperandType]
```

`this.` yazmayı unutmak:

```saqut title="nothis.sqt"
class Counter {
    private value : int = 0;

    public int get() {
        return value;
    }
}

int main() {
    return 0;
}
```

```text error
nothis.sqt:5:16: error: unknown name `value` [UndefinedName]
hint: a field is reached with `this.value` (DECISIONS.md L-7.9)
```

Eksik interface metodu:

```saqut title="missing.sqt"
interface Shape {
    double area();
}

class Square implements Shape {
}

int main() {
    return 0;
}
```

```text error
missing.sqt:5:1: error: `Square` does not implement `Shape.area` [TypeMismatch]
hint: add a public method with the same signature
```

## Alıştırma

Her basışta açılıp kapanan bir lamba yazın.

<details>
<summary>Yanıt</summary>

```saqut title="ans.sqt"
class Lamp {
    private on : bool = false;

    public void press() {
        this.on = !this.on;
    }

    public bool isOn() {
        return this.on;
    }
}

int main() {
    let lamp : Lamp = new Lamp();
    lamp.press();
    print(lamp.isOn().toString());
    lamp.press();
    print(lamp.isOn().toString());
    return 0;
}
```

```text output
true
false
```

</details>

Sırada: [generic'ler](/tr/generics/).
