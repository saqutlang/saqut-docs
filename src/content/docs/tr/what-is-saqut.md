---
title: saQut Nedir
description: saQut 2 nedir, size ne sunar ve bugün hangi parçaları çalışır.
---

saQut, **Linux x86-64** için statik tipli, derlenen bir dildir. Kaynak dosyaları
`.sqt` uzantılıdır. Derleyici bunları LLVM üzerinden makine koduna çevirir.

```c title="hello.sqt"
int main() {
    print("Hello, saQut");
    return 0;
}
```

```text output
Hello, saQut
```

## Dilde neler var

- **Tipler:** struct'lar, tekli kalıtımlı sınıflar, interface'ler, enum'lar ve generic'ler.
- **Açık dönüşüm:** bir değerin sayı tipi kendiliğinden değişmez; `as` yazarsınız.
- **Boş değer:** yalnız `opt<T>` boş olabilir.
- **Hatalar:** beklenen başarısızlıklar `Result<T>` değeridir. Sınır dışı indeks gibi bir yanlış, programı yakalanamayan bir panic ile durdurur.
- **Bellek:** nesneleri referans sayımı serbest bırakır; yalnız birbirini gösteren nesneleri döngü toplayıcı temizler. `free` yazmazsınız.
- **Eşzamanlılık:** `spawn` ile başlatılan green thread'ler, kanallar, `mutex` ve `atomic`. `async` ya da `await` yoktur.

## Durum

saQut 2 beta aşamasında. "Kararlı", yazılmış ve testlerle kapsanmış demektir;
sözdiziminin donduğu anlamına gelmez.

| Özellik | Durum |
|---|---|
| Struct, sınıf, interface, enum, generic, lambda, modül | Kararlı |
| `opt<T>`, `Result<T>`, sınır ve aritmetik denetimleri | Kararlı |
| Döngü toplayıcılı referans sayımı, `weak<T>` | Kararlı |
| Standart kütüphane: metin, dizi, matematik | Kararlı |
| Green thread, kanal, `mutex`, `atomic` | Beta |
| VS Code eklentisi (sözdizimi renklendirme) | Beta |
| Tek başına çalışan yürütülebilir dosya | Deneysel |
| gdb ve lldb için hata ayıklama bilgisi | Deneysel |
| C kodu çağırma, dosya ve ağ erişimi | Planlanıyor |
| Dil sunucusu ve hata ayıklayıcı bağlantısı | Planlanıyor |
| Tek dosyalık kurulum | Planlanıyor |

Sonraki sürüm için planlanan modül ve tipler [alpha.1 ile gelecekler](/tr/coming-in-alpha-1/) sayfasında listeli.

## saQut 1

1. sürüm farklı ve daha yalın bir dildir: onun için yazılan kod saQut 2 ile
derlenmez.
[`1.0.1` dalında](https://github.com/saqutlang/saqut/tree/1.0.1) duruyor; hazır
derlemeleri [Releases](https://github.com/saqutlang/saqut/releases) sayfasında.

## Lisans

saQut 2 [MIT lisansı](https://github.com/saqutlang/saqut/blob/v2/LICENSE) ile yayımlanır.
