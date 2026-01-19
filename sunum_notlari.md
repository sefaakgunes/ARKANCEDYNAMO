# Dynamo Eğitimi - Sunum Notları (Eğitmen Özel)

Bu dosya, kursiyerlerin görmeyeceği, sadece anlatım sırasında size rehberlik edecek notları içerir.

---

## 5. Slayt: BÖLÜM 1 - Dynamo Temellerine Giriş (Giriş Slaytı)

**Anlatım Önerisi:**
"Arkadaşlar, genel tanıtımın ardından şimdi asıl konumuza, yani **Bölüm 1: Dynamo Temellerine Giriş** kısmına başlıyoruz. Bu bölüm, görsel programlama dünyasına ilk adımımız olacak. Sadece bir aracın kullanımını değil, aslında işlerimizi nasıl daha akıllıca otomatize edebileceğimizin mantığını kavramaya başlayacağız. Hazırsanız, BIM süreçlerinde bizi bir adım öne çıkaracak olan bu güçlü ekosisteme derinlemesine dalalım."

---

## 6. Slayt: Dynamo Nedir ve Nasıl Çalışır? (Sandbox vs Plugin)

**Anlatım Önerisi:**
"Şimdi bir karışıklığı gidererek başlayalım: **Dynamo dediğimizde aslında iki farklı çalışma biçiminden bahsediyoruz.**

Birincisi **Sandbox**. Bunu Dynamo'nun 'saf' hali gibi düşünebilirsiniz. Herhangi bir programa (Revit, Civil 3D vb.) ihtiyaç duymadan, kendi başına (Stand-alone) açılan çekirdek motordur. Eğer sadece mantık kurmak veya BIM dışı geometrik denemeler yapmak istiyorsanız Sandbox'ı kullanırsınız.

İkincisi ve bizim en çok haşır neşir olacağımız ise **Plugin** hali. Bu sürüm, Revit veya Civil 3D gibi ana yazılımların içinden çalışır. Burada yaptığınız her işlem doğrudan projenizdeki duvarlara, pencerelere veya koordinatlara etki eder. Yani Sandbox laboratuvar ise, Plugin şantiyenin ta kendisidir."

---

## 7. Slayt: Dynamo'nun Özellikleri

**Anlatım Önerisi:**
"Dynamo'yu neden kullanmalıyız sorusunun cevabı aslında bu 4 temel özelliğinde gizli:

1.  **Görsel Programlama:** Programlama denince çoğumuzun gözünde karmaşık kod satırları canlanır. Dynamo burada devreye giriyor; kod yazmak yerine 'düğüm' dediğimiz kutucukları birbirine bağlayarak mantık kuruyoruz. Yani bir bilgisayar programcısı gibi düşünmeyi, kod yazmayı bilmeden öğreniyoruz.
2.  **Revit Entegrasyonu:** Dynamo, Revit'in 'arka kapısı' gibidir. Arayüzün size izin vermediği veya çok zorlandığınız işlemleri, Revit'in veri tabanına doğrudan erişerek saniyeler içinde yapmanızı sağlar.
3.  **Parametrik Tasarım:** En sevdiğim kısımlardan biri bu. Bir değişkeni değiştirdiğinizde (örneğin bir cephe panelinin genişliği), tüm modelin bu değişikliğe göre otomatik olarak kendini güncellemesini sağlıyoruz. Bu, revizyon süreçlerini bir kabus olmaktan çıkarıyor.
4.  **Otomasyon:** Ve nihayetinde her şeyin özü: Verimlilik. 3 saat sürecek olan bir pafta isimlendirme veya eleman kontrolü işini, 3 saniyede yapan bir script hazırlayarak kendimize ve yaratıcı işlerimize zaman kazandırıyoruz."

---

## 8. Slayt: Kullanım Alanları

**Anlatım Önerisi:**
"Şimdi ise 'Peki Dynamo ile tam olarak ne yapabiliriz?' sorusuna, yani en yaygın kullanım alanlarına bakalım:

1.  **Tasarım Otomasyonu:** Sadece standart kutu gibi binalar değil, hayal gücünüzü zorlayan o karmaşık, amorf veya organik geometrileri Dynamo ile tek tek çizmek yerine bir algoritmayla çok hızlı üretebiliriz.
2.  **Koordinasyon:** Farklı disiplinlerden gelen verilerin çakışmalarını yönetmek veya devasa bir Excel listesindeki veriyi hatasız bir şekilde Revit modeline işlemek için Dynamo hayat kurtarıcı bir köprüdür.
3.  **Sürdürülebilirlik:** Günümüzde bina performansı çok kritik. Dynamo ile güneş analizi, enerji verimliliği gibi çevresel faktörleri tasarım aşamasında simüle edip, binanın formunu bu verilere göre optimize edebiliriz."

---

## 9. Slayt: Neden Kullanmalıyız?

**Anlatım Önerisi:**
"Kullanım alanlarını gördük, peki Dynamo'nun bize kattığı 'asıl değer' nedir? Bunu 3 ana başlıkta özetleyebiliriz:

1.  **Hız:** Hepimizin en büyük sorunu zaman. Haftalar sürecek bir tasarımı veya gün boyu sürecek bir veri girişini, Dynamo ile saniyelere indirebilirsiniz. Hız burada sadece çabukluk değil, aynı zamanda size yaratıcılık için kalan ekstra zaman demektir.
2.  **Hassasiyet:** Yorgunken veya acele ederken hepimiz hata yapabiliriz. Ancak bir algoritma asla yorulmaz. Kurduğunuz mantık doğruysa, sonuç her zaman %100 hassasiyetle ve hatasız bir şekilde karşınıza çıkar. İnsan kaynaklı hataları minimize etmek BIM süreçlerinin en kritik parçasıdır.
3.  **Esneklik:** Geleneksel yöntemlerle 'şunu bir de böyle mi denesek?' demek bazen tüm projeyi baştan çizmek demektir. Dynamo ile kurduğumuz parametrik yapı sayesinde, sadece birkaç ayarı değiştirerek sınırsız sayıda alternatifi saniyeler içinde görebiliriz. Bu da tasarımın sınırlarını ortadan kaldırır."

---

## 10. Slayt: Çalışma Süreci (The Process)

**Anlatım Önerisi:**
"Şimdi biraz mutfağa girelim ve Dynamo’nun çalışma mantığına bakalım. **Dynamo, aslında bir ilişkiler ve eylemler dizisidir.**

Biz burada ne yapıyoruz? Farklı elemanları (Nodes) birbirine bağlayarak aslında kendi 'özel algoritmalarımızı' oluşturuyoruz. Klasik programlamada bu süreci binlerce satır kodla yapmanız gerekirken, burada yaptığınız tek şey mantıksal bir akış şeması çizmek.

En can alıcı nokta şu: **Tek bir satır kod yazmanıza gerek yok.** Sadece mantığınızı ve iş akışınızı düğümlerle ifade ederek, sonuçları anlık (gerçek zamanlı) olarak görebilirsiniz. Yani Dynamo, teknik bir engelin (kod bilmeme) sizi yaratıcı tasarımınızdan alıkoymasına izin vermeyen bir köprüdür."

---

## 11. Slayt: Başlatma (Launch)

**Anlatım Önerisi:**
"Peki, bu güçlü aracı nasıl çalıştırıyoruz? Dynamo'yu kullanmak için ekstra bir kurulum yapmanıza gerek yok; Revit veya Civil 3D ile birlikte hazır olarak geliyor. Programın üst menüsündeki **'Manage' (Yönet)** sekmesine gidiyoruz ve sağ taraftaki **'Dynamo'** butonuna tıklıyoruz."

---

## 12. Slayt: Başlatma (Launch) - Detaylı Adımlar

**Anlatım Önerisi:**
"Şimdi ekranda gördüğünüz görselle birlikte, Dynamo'yu nasıl başlatacağımızı adım adım inceleyelim. Bu çok basit bir işlem ama ilk kez kullananlar için önemli.

**Adım 1:** Öncelikle **Revit** veya **Civil 3D** programınızı açın. Herhangi bir proje dosyasında olabilirsiniz, hatta boş bir proje bile yeterli.

**Adım 2:** Programın en üst menü şeridine bakın. Burada birçok sekme var: Home, Insert, Annotate vs. Bizim ihtiyacımız olan **'Manage' (Yönet)** sekmesi. Buraya tıklayın.

**Adım 3:** Manage sekmesinin içinde, sağ tarafta **'Dynamo'** isminde bir buton göreceksiniz. İşte bu bizim kapımız. Bu butona tıkladığınızda Dynamo arayüzü açılacak.

**💡 İpucu:** İlk açılışta birkaç saniye yükleme süresi olabilir, sabırlı olun. Dynamo arka planda kütüphanelerini yüklüyor. Bir kere açıldıktan sonra sonraki açılışlar daha hızlı olacaktır.

**Ekstra Not:** Eğer Dynamo butonunu göremiyorsanız, muhtemelen Dynamo eklentisi yüklü değildir. Revit'in güncel sürümlerinde (2020 ve sonrası) Dynamo varsayılan olarak gelir, ancak eski sürümlerde ayrıca yüklemeniz gerekebilir.

Şimdi hep birlikte bu adımları uygulayalım ve Dynamo arayüzünü açalım."

---

## 12. Slayt: BÖLÜM 2 - Dynamo Player Kullanma

**Anlatım Önerisi:**
"Gelelim Dynamo ekosisteminin en verimli parçalarından birine: **Dynamo Player**. Her zaman arayüzdeki o karmaşık düğümlerle uğraşmamıza gerek yok. Bazen sadece bir düğmeye basıp sonucunu almak isteriz. İşte Player tam bu işe yarıyor. Şimdi bu pratik aracın gücünü keşfedelim."

---

## 13. Slayt: Mutfak vs Restoran (Felsefe)

**Anlatım Önerisi:**
"Dynamo ve Dynamo Player arasındaki farkı anlamak için çok sevdiğim bir benzetme var: **Mutfak ve Restoran**.

**Dynamo bir mutfaktır.** Burada malzemeler (veriler), bıçaklar (araçlar) ve tarifler (algoritmalar) vardır. Şef (yani siz), yemeği burada hazırlar, tadına bakar ve kurgular. Bu alan uzmanlık ve hazırlık gerektirir.

**Dynamo Player ise bir restorandır.** Müşteri (veya projedeki diğer ekip üyeleri) mutfağa girip yemeğin nasıl yapıldığıyla uğraşmaz. Menüden yemeği seçer (scripti seçer), varsa sosunu seçer (inputları girer) ve yemeği alır (run tuşuna basar). 

Yani işin 'zekasını' Dynamo'da biz kurguluyoruz, 'pratikliğini' ise Player ile tüm ekibin hizmetine sunuyoruz."

---

## 17. Slayt: Neler Yapılabilir? (Player Kullanım Alanları)

**Anlatım Önerisi:**
"Şimdi gelelim en heyecan verici kısma: **Dynamo Player ile gerçek dünyada neler yapabiliriz?** Ekranda 6 temel kullanım alanı görüyorsunuz. Her birini örneklerle açıklayalım:

### 1. 🔄 Batch İşlemler (Toplu İşlemler)
'Batch' kelimesi 'toplu' demektir. Diyelim ki projenizde 500 oda var ve hepsinin ismini değiştirmeniz gerekiyor. Normal yöntemle bu saatler sürer ve çok hataya açıktır. Dynamo Player ile hazır bir script seçer, yeni isimlendirme kuralını girersiniz ve **tek tıkla** tüm odaların ismi güncellenir. 

**Örnek:** 'Oda-01, Oda-02' yerine 'Yatak Odası-01, Yatak Odası-02' şeklinde toplu değişiklik.

### 2. 📊 Veri Transferi (Revit ↔ Excel)
Revit ile Excel arasında veri aktarımı yapmak çok yaygın bir ihtiyaçtır. Örneğin, bir Excel tablosunda oda isimleri, alanları ve kullanım amaçları var. Bu veriyi manuel olarak Revit'e girmek yerine, Player ile hazır bir script çalıştırarak **tüm veriyi otomatik olarak** Revit modeline aktarabilirsiniz.

**Ters Yön:** Revit'teki tüm duvar kalınlıklarını, uzunluklarını Excel'e aktarıp maliyet hesabı yapabilirsiniz.

### 3. 🔍 Audit (Denetim / Kalite Kontrol)
Büyük projelerde model hatalarını bulmak çok zordur. Dynamo Player ile bir 'denetim scripti' çalıştırarak:
- Boşlukta kalmış elemanları
- Yanlış yerleştirilmiş kapıları
- Eksik parametreleri
- Çakışan duvarları

otomatik olarak tespit edip **rapor halinde** size sunabilirsiniz.

**Faydası:** Projeyi teslim etmeden önce kalite kontrolü yapmak, hataları erkenden yakalamak.

### 4. 📐 Form Yönetimi (Parametrik Tasarım)
Diyelim ki bir cephe tasarımı yapıyorsunuz ve müşteri 'panellerin genişliğini biraz daha dar yapalım' diyor. Normal yöntemle tüm cepheyi yeniden çizmeniz gerekir. Ancak parametrik bir script ile sadece **bir slider'ı** kaydırarak tüm cephenin formunu anlık olarak değiştirebilirsiniz.

**Örnek:** Bir amfiteatrın basamak sayısını, yüksekliğini veya eğimini slider ile ayarlamak.

### 5. 📋 Hata Önleme (Güvenli Girdi)
Player'ın en büyük avantajlarından biri, kullanıcının **sadece belirlediğiniz alanlara** veri girmesine izin vermesidir. Örneğin, bir script hazırladınız ve kullanıcıdan sadece 'kat sayısı' girmesini istiyorsunuz. Player, kullanıcının yanlışlıkla başka bir şeyi değiştirmesini engeller.

**Faydası:** Ekip üyeleri Dynamo bilmese bile, güvenli bir şekilde scriptleri kullanabilir.

### 6. ⚡ Hız (Zaman Kazanımı)
Tüm bu işlemlerin ortak noktası: **Hız**. Saatler sürecek bir işi saniyelere indirmek. Player, bu hızı **teknik bilgi gerektirmeden** tüm ekibe sunar.

**Gerçek Senaryo:** Bir mimarlık ofisinde, proje yöneticisi Dynamo bilmiyor ama hazır scriptler sayesinde günlük raporları tek tıkla alıyor.

---

**Kapanış Vurgusu:**
'Gördüğünüz gibi, Dynamo Player sadece bir araç değil, aslında **ekip çalışmasını demokratikleştiren** bir köprüdür. Siz scripti bir kere yazıyorsunuz, tüm ekip bundan faydalanıyor. Bu da BIM süreçlerinde verimliliği katlanarak artırıyor.'"

---

## 18. Slayt: Is Input / Is Output (Girdi ve Çıktı Kontrolü)

**Anlatım Önerisi:**
"Şimdi Player'ı kullanıcı dostu yapan iki önemli özelliğe bakalım: **'Is Input' ve 'Is Output'**.

### 📥 "Is Input" (Girdi)
Dynamo'da bir düğüme sağ tıklayıp **'Is Input'** işaretini koyduğunuzda, o düğüm Player'da **kullanıcının değiştirebileceği bir kontrol** olarak görünür.

**Örnek:** Bir Number Slider'ı 'Is Input' yaparsanız, Player'ı açan kişi bu slider'ı görecek ve kat sayısını kendisi ayarlayabilecektir.

**Ne zaman kullanılır?**
- Kat sayısı, panel genişliği gibi değişken değerler
- Oda isimleri, etiket metinleri
- Açık/Kapalı seçenekleri
- Excel dosyası seçimi

### 📤 "Is Output" (Çıktı)
Bir düğümü **'Is Output'** yaparsanız, sonuç Player ekranında **rapor olarak gösterilir**.

**Örnek:** 'Değiştirilen oda sayısı' düğümünü output yaparsanız, Player'da şöyle görünür:
> **Değiştirilen Oda Sayısı:** 487

**Ne zaman kullanılır?**
- İşlem sonuçları (örn: 'Toplam alan: 1250 m²')
- Onay mesajları ('İşlem tamamlandı')
- Hata uyarıları ('5 eleman bulunamadı')

---

**Özet:**
'Is Input' = Kullanıcı ne girecek?  
'Is Output' = Kullanıcı ne görecek?

Bu ikisini doğru kullanarak, karmaşık scriptleri bile **herkesin kullanabileceği** araçlara dönüştürebilirsiniz."

---

## 21. Slayt: Main Workspace (Ana Çalışma Alanı)

**Anlatım Önerisi:**
"Şimdi Dynamo'nun mutfağına, yani **Ana Çalışma Alanına** giriyoruz. Algoritmalarımızı oluşturduğumuz bu platformda her şeyin bir yeri var. Ekranda gördüğünüz 4 temel bölgeyi tanıyalım:

### 1. 📂 All Active Tabs (Aktif Sekmeler)
Tıpkı bir internet tarayıcısında olduğu gibi, Dynamo'da da aynı anda birden fazla çalışma sayfasıyla (script) çalışabilirsiniz. Üstteki sekmeler arasında geçiş yaparak farklı projeler üzerinde eş zamanlı işlem yapabiliriz. 
- **Home:** Ana çalışma alanınız.
- **Custom Node:** Kendi oluşturduğunuz özel düğümlerin sekmeleri.

### 2. 👁️ Preview Mode (Önizleme Modu)
En sağ üstte bulacağınız bu simgeler, çalışma alanınızı nasıl göreceğinizi belirler.
- **Node View:** Sadece düğümleri ve algoritmanızı görürsünüz.
- **Background 3D Preview:** Arka planda Revit modelinizin veya oluşturduğunuz geometrinin 3D görüntüsünü görürsünüz. İkisi arasında geçiş yaparak hem mantığı hem de sonucu kontrol edebilirsiniz.

### 3. 🔍 Zoom/Pan Controls (Gezinme Araçları)
Karmaşık bir algoritma kurduğunuzda, çalışma alanı çok büyüyebilir. Sağ taraftaki bu araçlar ile:
- Yakınlaşabilir (Zoom)
- Uzaklaşabilir
- 'Fit to Screen' butonu ile tüm algoritmayı ekrana sığdırabilirsiniz.

### 4. 🧩 Node in Workspace (Algoritma Düğümleri)
Çalışma alanının tam ortasında duran kutucuklar (Nodes), bizim yapı taşlarımızdır. Her bir kutu bir işlemi temsil eder. Onları birbirine kablolarla bağlayarak mantıksal akışımızı oluştururuz.

---

**Önerilen Aktivite:**
'Şimdi lütfen herkes farelerini orta alanda gezdirsin, tekerlek ile yakınlaşıp uzaklaşın ve sağ üstteki önizleme butonlarına birer kez basarak arka planın nasıl değiştiğini görün. Burası bizim oyun alanımız!'"

---

## 22. Slayt: Active Tabs (Aktif Sekmeler)

**Anlatım Önerisi:**
"Bir önceki slaytta sekmelerden bahsetmiştik. Şimdi bu sekmelerin iki farklı türünü daha yakından tanıyalım. Dynamo'da temelde iki tip çalışma alanı sekmesi vardır:

### 1. 🏠 Home Workspace (Ana Çalışma Alanı)
Dynamo'yu açtığınızda veya 'New' dediğinizde karşınıza çıkan varsayılan ekrandır.
- Tüm ana algoritmalarımızı burada kurarız.
- Her Dynamo penceresinde **sadece bir adet** Home sekmesi açık olabilir.
- Revit projenizle doğrudan konuşan ana merkez burasıdır.

### 2. 🧩 Custom Node Workspace (Özel Düğüm Alanı)
Burası, kendi 'özel düğümlerimizi' oluşturduğumuz özel laboratuvardır.
- Eğer bir işlemi çok sık yapıyorsanız, o işlemi tek bir kutu (Node) haline getirmek için burayı kullanırsınız.
- Home sekmesinin aksine, aynı anda **birden fazla** Custom Node sekmesi açık olabilir.
- Bir Custom Node'u hazırlayıp kaydettiğinizde, onu tıpkı kütüphanedeki diğer düğümler gibi Home sekmenizde kullanmaya başlayabilirsiniz.

---

**Eğitmen Notu:**
Kursun ilerleyen aşamalarında kendi düğümlerimizi oluştururken buraya tekrar döneceğiz. Şimdilik sadece, sekmelerin renklerinin ve başlıklarının farklı olabileceğini, bunun da farklı bir 'çalışma tipinde' olduğunuzu gösterdiğini bilmeniz yeterli."

---

## 23. Slayt: Preview Mode (Görünüm Modları)

**Anlatım Önerisi:**
"Dynamo'da hem kodumuzu hem de bu kodun sonucunda oluşan 3D geometriyi aynı alan içerisinde görebiliyoruz. Peki, bu iki dünya arasında nasıl geçiş yapıyoruz? İşte iş akışınızı hızlandıracak 3 farklı yöntem:

### 1. 🖱️ Sağ Üst İkonlar
Çalışma alanının en sağ üst köşesine baktığınızda iki ana buton göreceksiniz. 
- Birincisi düğümlerinizi düzenlediğiniz **Graph Preview** modudur.
- İkincisi ise oluşan 3D nesneleri incelediğiniz **3D Preview** modudur.
Bu ikonlara tıklayarak odak noktanızı değiştirebilirsiniz.

### 2. 🖱️ Sağ Tık Menüsü
Diyelim ki fareniz çalışma alanının ortasında ve yukarı gitmek istemiyorsunuz. Boş bir alana sağ tıklayın! Açılan menüde **'Switch to Geometry View'** veya **'Switch to Node View'** seçeneklerini göreceksiniz. Bu, çalışma alanında hızlıca gezinmek için harika bir yoldur.

### 3. ⌨️ Kısayol: Ctrl + B
Ve işte en usta kullanıcıların sıklıkla kullandığı yöntem: **Ctrl + B**. Bu kısayol, sizi anında iki mod arasında 'teleport' eder. Düğmeleri bağlarken bir anda Ctrl+B yapıp sonuca bakmak, sonra tekrar Ctrl+B ile düğümlere dönmek Dynamo'daki en temel reflekstir.

---

**💡 Önemli İpucu:**
- **Node View** modundayken fare tekerleği düğümler üzerinde gezinmenizi sağlar.
- **3D Preview** modundayken fare tekerleği 3D geometri üzerinde dönmenizi ve yaklaşmanızı sağlar.

Hadi şimdi herkes bir kez **Ctrl + B** yaparak bu iki dünya arasındaki farkı deneyimlesin!"

---

## 24. Slayt: Zoom/Pan Controls (Navigasyon)

**Anlatım Önerisi:**
"Arayüzün iki farklı modu olduğunu gördük. Şimdi bu modlarda faremizi nasıl kullanacağımızı, yani navigasyon kurallarımızı öğrenelim. Dynamo'da fare hareketleri, bulunduğunuz moda göre değişiklik gösterir:

### a. Graph Preview Mode (Düğüm Görünümü)
Bu modda fareniz algoritmanızı yönetir:
- **Sol-Tık:** Tek bir düğümü seçmek için kullanılır.
- **Sol-Tık + Sürükle:** Ekranı tarayarak birden fazla düğümü grup halinde seçmenizi sağlar.
- **Orta Tekerlek:** İleri-geri yaparak algoritmanıza yakınlaşır veya uzaklaşırsınız.
- **Orta-Tık + Sürükle (Pan):** Çalışma alanını kağıdı kaydırır gibi hareket ettirmenizi sağlar.
- **Sağ-Tık:** Boş bir alanda sağ tıkladığınızda 'In-Canvas Search' menüsü açılır. Düğüm ismini biliyorsanız kütüphaneye gitmeden buradan hızlıca çağırabilirsiniz.

### b. 3D Preview Mode (Geometri Görünümü)
Bu modda fareniz 3D nesneleri incelemenizi sağlar:
- **Orta Tekerlek:** Geometriye yaklaşmanızı veya uzaklaşmanızı sağlar.
- **Orta-Tık + Sürükle (Pan):** Bakış açınızı değiştirmeden kamerayı sağa sola kaydırır.
- **Sağ-Tık + Sürükle (Orbit):** İşte en önemli fark! Bu hareket ile 3D modelinizin etrafında dönebilir, nesneye her açıdan bakabilirsiniz.

---

**💡 Profesyonel İpucu:**
'3D modunda gezinirken bazen model çok uzaklaşabilir ve kaybolabilir. Eğer bir nesne seçiliyse sağ taraftaki **Zoom to Fit** butonuna basın veya nesne seçiliyken **L** tuşuna basın. Bu işlem kamerayı doğrudan seçili objeye odaklayacaktır.'

**Önerilen Aktivite:**
'Hadi herkes bir kez sağ tıklayıp arama menüsünü açsın, sonra Ctrl+B ile 3D moda geçip sağ tıkla modelin etrafında dönmeyi denesin.'"

---

## 25. Slayt: Node in Workspace (Düğüm Seçimi)

**Anlatım Önerisi:**
"Çalışma alanında gezinmeyi öğrendik, şimdi bu alandaki objelerle, yani düğümlerle nasıl etkileşime geçeceğimizi görelim. Dynamo'da seçim yapmanın iki temel yolu vardır:

### 1. Tekil Seçim (Single Selection)
Herhangi bir düğümü seçmek için farenizin sol tuşuyla üzerine bir kez tıklamanız yeterlidir. Seçilen düğümün etrafında mavi bir çerçeve oluşur. Bu, o düğümün aktif ve 'odak noktasında' olduğunu gösterir.

### 2. Çoklu Seçim (Multiple Selection)
Aynı anda birden fazla düğümü seçip hareket ettirmek veya silmek istiyorsanız:
- Çalışma alanında boş bir yere sol tıklayın.
- Parmağınızı basılı tutarak farenizi sürükleyin.
- Ekranda oluşan mavi seçim kutusunun içine giren tüm düğümler seçilecektir.

---

**Eğitmen İçin İpucu:**
'Çoklu seçim kutusu kurarken iki yöntem vardır: Soldan sağa çekerseniz sadece kutunun tamamen içine girenleri, sağdan sola çekerseniz kutuya dokunan her şeyi seçersiniz.' (Not: Bu özellik sürüme göre değişebilir, derste denemekte fayda var.)

**Önerilen Aktivite:**
'Şimdi ekrana birkaç rastgele düğüm ekleyin ve önce tek tek, sonra toplu olarak seçip çalışma alanında farklı yerlere taşımayı deneyin. Bu, el alışkanlığı kazanmak için önemlidir.'"

---

## 32. Slayt: Düğüm (Node) Anatomisi

**Anlatım Önerisi:**
"Arayüzün her köşesini gezdik, kütüphaneden düğümleri çağırdık. Şimdi bu düğümlerin içine, yani 'anatomisine' bakma vakti. Bir düğüm sadece bir kutu değildir; üzerindeki her detay bize bir bilgi verir:

### 1. 📛 Name (İsim Alanı)
Düğümün en üstündeki koyu renkli kısımdır. Genellikle **'Category.Name'** formatındadır. 
- **Örnek:** 'Point.ByCoordinates'. Bu isim bize bu düğümün hangi kütüphaneden geldiğini ve ne işe yaradığını söyler.

### 2. 📦 Main Body (Ana Gövde)
İsim alanının altındaki geniş bölgedir. 
- Eğer düğüm bir değer tutuyorsa (örneğin bir sayı), o değeri burada görebilirsiniz. 
- Gövdenin herhangi bir yerine sağ tıklayarak o düğüme özel ayarları (Rename, Help vb.) görebilirsiniz.

### 3. 🔌 Ports (Giriş ve Çıkış Portları)
Düğümün sol ve sağ tarafındaki bağlantı uçlarıdır. 
- **Giriş Limanları (Left):** Algoritmanız için gereken malzemeleri (input) buraya bağlarsınız. 
- **Çıkış Limanları (Right):** Düğümün işlediği sonucun çıktığı (output) yerdir. 
- Fareyle porta yaklaştığımızda çıkan **'Port Label'**, o portun ne tür bir veri beklediğini bize söyler.

### 4. ⚙️ Default Value (Varsayılan Değer)
Bazı giriş limanlarına hiçbir şey bağlamasanız bile çalışırlar. 
- Giriş portuna sağ tıkladığınızda eğer **'Use Default Value'** seçeneği işaretliyse, düğüm kendi içindeki hazır değerle (örn: 0) çalışmaya devam eder.

### 5. ♾️ Lacing Icon (Eşleme Simgesi)
Düğümün sağ alt köşesinde gördüğünüz küçük simgedir. 
- Bu simge, düğümün birden fazla veriyle (liste) nasıl başa çıkacağını belirler. (İlerleyen derslerde bu konuya 'Lacing' başlığı altında detaylıca bakacağız.)

---

**Önerilen Aktivite:**
'Herkes kütüphaneden bir "Point.ByCoordinates" düğümü çağırsın. Sol taraftaki X, Y, Z girişlerinin üzerine farenizi getirin; beklenen veri tipini (double) görelim. Şimdi sağ taraftaki "Point" çıkışına bakın. Tebrikler, ilk düğümünüzün röntgenini çektiniz!'"

