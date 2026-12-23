---
title: "Uygulama: yapılacaklar listesi"
description: "Yapılacaklar listesini dosyada tutan küçük bir program: ekle, listele, sil."
---

Bu uygulamada işlerinizi hatırlayan bir program yazacaksınız. İşler bir dosyada tutulur; programı yeniden çalıştırdığınızda yerindedirler. [Dosyaları](/tr/fs/), [`utf8`](/tr/encoding/), [standart girdiyi](/tr/standard-streams/), [dizileri](/tr/arrays/) ve [hataları](/tr/errors/) kullanacaksınız.

## 1. adım: dosyaya yaz ve geri oku

Dosyada bayt durur. `encode` metni bayta, `decode` baytı metne çevirir. Okuma da yazma da başarısız olabilir; bu yüzden `Result<void>` döndüren bir fonksiyonun içindedirler ve her çağrı `?` ile biter.

```saqut title="step1.sqt"
import { writeFile, readFile } from "fs";
import { encode, decode } from "utf8";

Result<void> work() {
    writeFile("todo.txt", encode("buy milk\ncall the school\n"))?;
    print(decode(readFile("todo.txt")?)?);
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
buy milk
call the school

```

Her iş kendi satırındadır: `\n` satır sonudur.

## 2. adım: dosyayı listeye çevir

Programda işlerin listesi bir `string[]` dizisidir. `load` dosyayı okuyup satırlara böler; dosya henüz yoksa liste boştur. `save` satırları yeniden birleştirip dosyaya yazar.

```saqut title="step2.sqt"
import { writeFile, readFile, existsFile } from "fs";
import { encode, decode } from "utf8";

Result<string[]> load(path : string) {
    let tasks : string[] = [];
    if (!existsFile(path)) {
        return tasks;
    }
    let text : string = decode(readFile(path)?)?;
    for (const line : string in text.split("\n")) {
        if (line != "") {
            tasks.push(line);
        }
    }
    return tasks;
}

Result<void> save(path : string, tasks : string[]) {
    let text : string = "";
    for (const task : string in tasks) {
        text = text + task + "\n";
    }
    writeFile(path, encode(text))?;
    return;
}

Result<void> work() {
    let tasks : string[] = load("todo.txt")?;
    tasks.push("buy milk");
    save("todo.txt", tasks)?;
    print(load("todo.txt")?.length);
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
1
```

Bu programı ikinci kez çalıştırırsanız `2` yazar: ilk iş hâlâ dosyadadır.

## 3. adım: komutlar

Şimdi program her satırda bir komut okuyor: `add <iş>`, `list` ya da `remove <numara>`. Girdi bitince `readLine` `null` verir ve döngü orada durur. Çalıştırın, komutları yazın ve Ctrl+D ile bitirin. Aşağıdaki örnek `todo.txt` dosyası yokken başlar.

```saqut title="todo.sqt"
import { writeFile, readFile, existsFile } from "fs";
import { readLine } from "stdin";
import { encode, decode } from "utf8";

Result<string[]> load(path : string) {
    let tasks : string[] = [];
    if (!existsFile(path)) {
        return tasks;
    }
    let text : string = decode(readFile(path)?)?;
    for (const line : string in text.split("\n")) {
        if (line != "") {
            tasks.push(line);
        }
    }
    return tasks;
}

Result<void> save(path : string, tasks : string[]) {
    let text : string = "";
    for (const task : string in tasks) {
        text = text + task + "\n";
    }
    writeFile(path, encode(text))?;
    return;
}

void show(tasks : string[]) {
    if (tasks.isEmpty()) {
        print("nothing to do");
    }
    for (let i : int = 0; i < tasks.length; i += 1) {
        print((i + 1).toString() + ". " + tasks[i]);
    }
}

Result<void> run(path : string) {
    let tasks : string[] = load(path)?;
    while (true) {
        const line : string = readLine()? else { break; };
        if (line.startsWith("add ")) {
            tasks.push(line.slice(4, line.length).trim());
            save(path, tasks)?;
        } else if (line == "list") {
            show(tasks);
        } else if (line.startsWith("remove ")) {
            let number : int = int.parse(line.slice(7, line.length)) ?? 0;
            if (number >= 1 && number <= tasks.length) {
                print("removed: " + tasks.removeAt(number - 1));
                save(path, tasks)?;
            } else {
                print("no such task");
            }
        } else {
            print("commands: add <task>, list, remove <number>");
        }
    }
    return;
}

int main() {
    run("todo.txt") catch e {
        print(e.message);
    };
    return 0;
}
```

```text input
add buy milk
add call the school
list
remove 1
remove 9
list
hello
```

```text output
1. buy milk
2. call the school
removed: buy milk
no such task
1. call the school
commands: add <task>, list, remove <number>
```

`slice(4, line.length)`, `add` sözcüğünü ve boşluğu keser. `int.parse(...) ?? 0` yanlış bir sayıyı 0 yapar; 0 bir iş numarası olmadığı için program durmaz, bunu söyler.

## Sık yapılan yanlış

Numarayı denetlemeden silmek. İki işlik bir listede `tasks.removeAt(8)` programı [panic](/tr/errors/#panic) ile durdurur. Programdaki gibi önce aralığı denetleyin.

## Alıştırma

Bütün işleri silen bir `clear` komutu ekleyin.

<details>
<summary>Cevap</summary>

Son `else`'ten önce şu dalı ekleyin:

```saqut fragment
} else if (line == "clear") {
    tasks.clear();
    save(path, tasks)?;
```

</details>
