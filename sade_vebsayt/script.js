const topics = [
  {
    title: "Dəyişənlər",
    text: "Dəyişən məlumatı adla yadda saxlayır. Python-da tipi ayrıca yazmaq lazım deyil.",
    code: `ad = "Aysel"
yas = 21
print(ad, yas)`,
    output: "Aysel 21",
  },
  {
    title: "Şərtlər",
    text: "if, elif və else ilə proqram şərtdən asılı olaraq fərqli kod icra edir.",
    code: `bal = 78

if bal >= 90:
    print("Əla")
elif bal >= 60:
    print("Keçdi")
else:
    print("Kəsildi")`,
    output: "Keçdi",
  },
  {
    title: "Dövrlər",
    text: "for dövrü eyni kodu ardıcıllığın hər elementi üçün təkrarlayır.",
    code: `for i in range(1, 4):
    print(i, "x 5 =", i * 5)`,
    output: "1 x 5 = 5\n2 x 5 = 10\n3 x 5 = 15",
  },
  {
    title: "Siyahılar",
    text: "Siyahı bir neçə dəyəri sırayla saxlayır. İndekslər 0-dan başlayır.",
    code: `meyveler = ["alma", "nar"]
meyveler.append("heyva")
print(meyveler[0])
print(len(meyveler))`,
    output: "alma\n3",
  },
  {
    title: "Lüğətlər",
    text: "Lüğət dəyərləri açar sözlə saxlayır və həmin açarla tapır.",
    code: `telebe = {"ad": "Murad", "bal": 92}
print(telebe["ad"])
print(telebe.get("qrup", "yoxdur"))`,
    output: "Murad\nyoxdur",
  },
  {
    title: "Funksiyalar",
    text: "Funksiya kodu bir dəfə yazıb istənilən qədər çağırmağa imkan verir.",
    code: `def orta(ededler):
    return sum(ededler) / len(ededler)

print(orta([80, 90, 100]))`,
    output: "90.0",
  },
];

const $ = (id) => document.getElementById(id);

function setOutput(visible) {
  $("output").hidden = !visible;
  $("toggle").setAttribute("aria-expanded", visible);
  $("toggle").textContent = visible ? "Nəticəni gizlət" : "Nəticəni göstər";
}

function show(index) {
  const topic = topics[index];
  $("title").textContent = topic.title;
  $("text").textContent = topic.text;
  $("code").textContent = topic.code;
  $("output").textContent = topic.output;
  setOutput(false);
  [...$("topics").children].forEach((button, i) =>
    button.setAttribute("aria-current", i === index)
  );
}

topics.forEach((topic, index) => {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = topic.title;
  button.addEventListener("click", () => show(index));
  $("topics").append(button);
});

$("toggle").addEventListener("click", () => setOutput($("output").hidden));

show(0);
