class Grammar:
    def __init__(self, non_terminals, terminals, productions, start_symbol):
        self.non_terminals = non_terminals
        self.terminals = terminals
        self.productions = productions
        self.start_symbol = start_symbol

    def trobar_simbols_fecunds(self):
        fecunds = set()
        omega = set()
        print(f"Algorisme símbols fecunds:\n")
        counter = 0
        char = '{}'
        print(f"\tVolta: {counter}")

        for symbol, productions in self.productions.items():
            for option in productions:

                if symbol in fecunds:
                    continue

                if all(s in self.terminals.union(set("")) for s in option):
                    fecunds.add(symbol)
                    print(f"\t\t{symbol} és fecund: ({symbol} -> {option}) fa que sigui fecund\t\tAcumulador:{char if len(fecunds) == 0 else fecunds}\n")

                else:
                    print(f"\t\t{symbol} no és fecund: ({symbol} -> {option})\t\t\tAcumulador:{'{}'  if len(fecunds) == 0 else fecunds}\n")


        while fecunds != omega:
            counter +=1
            print(f"\tVolta: {counter}\n")
            omega = fecunds

            for symbol, productions in self.productions.items():
                if symbol in fecunds:
                    continue

                for option in productions:
                    if all(s in fecunds or s in self.terminals.union(set("")) for s in option):
                        print(f"\t\t{symbol} és fecund: ({symbol} -> {option}) fa que sigui fecund\t\tAcumulador:{char  if len(fecunds) == 0 else fecunds}\n")
                        fecunds.add(symbol)
                        break
                    else:
                        print(f"\t\t{symbol} no és fecund: ({symbol} -> {option})\t\t\tAcumulador:{'{}'  if len(fecunds) == 0 else fecunds}\n")

        print(f"Símbols fecunds: {fecunds}\t Símbols no fecunds: {self.non_terminals.difference(fecunds)}\n")
        return fecunds

    def trobar_simbols_accessibles(self):
        omega = set()
        accessibles = {self.start_symbol}

        print(f"Algorisme símbols accessibles:\n")
        counter = 0

        while accessibles != omega:
            counter += 1
            print(f"\tVolta: {counter}")
            omega = accessibles
            nous_accessibles = set()

            for symbol in accessibles:
                if symbol in self.productions:
                    for option in self.productions[symbol]:
                        for s in option:
                            if s not in nous_accessibles and s not in accessibles:
                                print(f"\t\t{s} és accessible: ({symbol} -> {option}) on {s} es troba a {option}\t\tAcumulador:{accessibles}\n")
                                nous_accessibles.add(s)

            accessibles = accessibles.union(nous_accessibles)
            if accessibles == omega:
                print(f"\t\tAcumulador: {accessibles}\n")

        print(f"Símbols accessibles: {accessibles}\t Símbols no accessibles: {self.non_terminals.union(self.terminals).difference(accessibles)}\n")
        return accessibles

    def clean_grammar(self):

        fecunds = self.trobar_simbols_fecunds()


        self.non_terminals = self.non_terminals.intersection(fecunds)

        noves_produccions = {}
        for symbol in self.non_terminals:
            if symbol in self.productions:
                opcions = []
                for option in self.productions[symbol]:

                    if all(s in fecunds or s in self.terminals.union(set("")) for s in option):
                        opcions.append(option)

                if opcions:
                    noves_produccions[symbol] = opcions

        self.productions = noves_produccions


        accessibles = self.trobar_simbols_accessibles()


        self.non_terminals = self.non_terminals.intersection(accessibles)


        noves_produccions = {}
        for symbol in self.non_terminals:
            if symbol in self.productions:
                opcions = []
                for option in self.productions[symbol]:

                    if all(s in accessibles or s in self.terminals for s in option):
                        opcions.append(option)

                if opcions:
                    noves_produccions[symbol] = opcions

        self.productions = noves_produccions

        used_terminals = set()
        for symbol, productions in self.productions.items():
            for option in productions:
                for s in option:
                    if s in self.terminals:
                        used_terminals.add(s)

        self.terminals = used_terminals

        print("Gramàtica netejada\n")
        return self

    def print_productions(self):
        print("Produccions:\n")
        for symbol, prod in self.productions.items():
            print(f"\t{symbol} -> {prod}\n")


def main():
    print("Benvingut al simplificador de gramàtiques.")
    print("Si us plau, introduïu la gramàtica amb el següent format:")
    print("Símbols no terminals (separats per coma, exemple: S,A,B,C): ")
    non_terminals_input = input().strip()
    non_terminals = set(non_terminals_input.split(','))

    print("Símbols terminals (separats per coma, exemple: a,b,c): ")
    terminals_input = input().strip()
    terminals = set(terminals_input.split(','))

    print("Símbol inicial: ")
    start_symbol = input().strip()

    if start_symbol not in non_terminals:
        print(f"Error: El símbol inicial {start_symbol} no està en els símbols no terminals.")
        return

    productions = {}
    print("Introduïu les produccions (format: No_terminal -> producció1 | producció2 | ...):")
    print("Exemple: S -> aAa | B | D")
    print("Introduïu 'fi' quan hagueu acabat.")

    while True:
        production_input = input().strip()
        if production_input.lower() == 'fi':
            break

        try:
            left_side, right_side = production_input.split('->')
            left_symbol = left_side.strip()
            if left_symbol not in non_terminals:
                print(f"Error: {left_symbol} no és un símbol no terminal. Torneu a introduir la producció.")
                continue

            options = [option.strip() for option in right_side.split('|')]
            production_list = []

            for option in options:
                # Convertim la cadena en una llista de símbols (assumim que cada caràcter és un símbol)
                symbols = list(option)
                # Filtrem símbols buits que podrien sorgir d'espais extres
                symbols = [s for s in symbols if s.strip()]

                # Si l'opció era una cadena buida, representem-la com a llista amb una cadena buida
                if len(symbols) == 0:
                    symbols = [""]

                production_list.append(symbols)

            if left_symbol in productions:
                productions[left_symbol].extend(production_list)
            else:
                productions[left_symbol] = production_list

        except ValueError:
            print("Format incorrecte. Utilitzeu 'No_terminal -> producció1 | producció2 | ...'")

    gramatica = Grammar(non_terminals, terminals, productions, start_symbol)

    print(f"\nGramàtica actual: G = ({non_terminals}, {terminals}, {start_symbol})\n")
    gramatica.print_productions()

    gramatica = gramatica.clean_grammar()

    print(f"Gramàtica simplificada: G = ({gramatica.non_terminals}, {gramatica.terminals}, {gramatica.start_symbol})")
    gramatica.print_productions()


if __name__ == "__main__":
    main()
