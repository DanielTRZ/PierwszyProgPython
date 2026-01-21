
# Online Python - IDE, Editor, Compiler, Interpreter
wiek = int(input("Podaj swój wiek: "))
if wiek >= 18:
    print("Jesteś pełnoletni Cena biletu to  : 20zł ")
    płatnosc = input ("Zapłać kartą (wpisz pin  : 1111): ")
    
    if płatnosc == "1111":
        print("Płatność kartą przyjęta.")
        print("Zapłaciłeś 20 zł.")
        print("Bilet kupiony .Milego seansu! ")
    else:
        print("Płatność nie została potwierdzona.")
else:
    print("To seans dla dorosłych.")
    print ("Niestety , nie możesz wejść.")
    
    