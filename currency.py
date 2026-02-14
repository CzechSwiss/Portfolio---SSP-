while True:
 what_currency = input("jakou měnu (pesos, soles, reais, all, konec)?:   ")
 if what_currency == "pesos":
  pesoss = float(input("kolik mate pesos?\n"))
  USpesos = pesoss * 0.00024
  print(f"máte v převodu z Kolumbijských pesos na dolar:{round(USpesos, 2)}$")
 
 elif what_currency == "soles":
  soless = float(input("kolik máte solů?\n"))
  USsoles = soless * 0.28
  print(f"máte v převodu ze Peruanských solů na dolar {round(USsoles, 2)}$")
 elif what_currency == "reais":
 
  reaiss = float(input("kolik máte realů\n"))
  USreais = reaiss * 0.1760
  print(f"máte v převodu z Brazilských realů na dolar {round(USreais, 2)}$")

 elif what_currency == "all":
  pesos = float(input("kolik mate pesos?\n"))
  soles = float(input("kolik máte solů?\n"))
  reais = float(input("kolik máte realů\n"))
  USpesos = pesos * 0.00024
  USsoles = soles * 0.28
  USreais = reais * 0.1760
  print(f"máte v převodu z Kolumbijských pesos na dolar:{round(USpesos, 2)}$")
  print(f"máte v převodu ze Peruanských solů na dolar {round(USsoles, 2)}$")
  print(f"máte v převodu z Brazilských realů na dolar {round(USreais, 2)}$")
  print(f"vše to dělá dohromady:{round(USpesos + USsoles + USreais, 2)}$")
 elif what_currency == "konec":
  break