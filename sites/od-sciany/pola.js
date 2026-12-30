// Sprawdzanie pól formularza: zwraca treść błędu albo pusty tekst.
// litery, między nimi pojedynczy odstęp, łącznik, apostrof albo kropka skrótu; choć jedno słowo ma dwie litery
const slowa=v=>v.length<=60&&/^\p{L}+\.?(?:(?: |-| - |['’])\p{L}+\.?)*$/u.test(v)&&/\p{L}{2}/u.test(v)&&!/^\S+\.$/.test(v);
export const POLA={
 imie:v=>slowa(v)?'':'Wpisz imię.',
 msc:v=>slowa(v)?'':'Wpisz nazwę miejscowości.',
 // numer: opcjonalne +48 lub 0048, potem dziewięć cyfr, między nimi najwyżej jeden odstęp lub łącznik
 tel:v=>/^(?:(?:\+|00)48[ -]?)?[1-9](?:[ -]?\d){8}$/.test(v.replace(/^((?:(?:\+|00)48[ -]?)?)\((\d{2})\)/,'$1$2'))?'':'Wpisz dziewięć cyfr numeru.'};
