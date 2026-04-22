class Simplex:
    def __init__(self, txt):
        txt = self.limparInput(txt)
        # função
        self.fun = 'min' if 'min' in txt['F'] else 'max'

        # variáveis
        self.var = [i2[1] for i2 in [self.separaProd(i) for i in txt['F'][5:].split('+')]]
        
        # funções
        self.funcoes = [Funcao(f,self.var) for f in txt['SA']]

        # tabela
        self.tabela = Tabela(self.var, self.funcoes)

        self.res = None
    
    def limparInput(self, txt):
        txt = txt.replace(' ', '').replace('\t','').replace(' ','').replace('≥','>=').replace('≤','<=')
        txt = txt.lower().replace('sa:','sa').split('sa')
        txt = {'F' : txt[0][:].split('\n'), 'SA' : txt[1][:].split('\n')}
        aux = {'F' : [], 'SA' : []}
        for k, lista in txt.items():
            for e in lista:
                if e != '':
                    aux[k].append(e)
        aux['F'] = aux['F'][0]
        aux['SA'] = aux['SA'][:-1]
        return aux

    def separaProd(self, termo):
        digitos = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '.']
        for i in range(len(termo)):
            if termo[i] not in digitos:
                return [1 if i == 0 else float(termo[:i]),termo[i:]]


class Funcao:
    def __init__(self, funcao, variaveis):
        self.comp = '>=' if '>=' in funcao else '<=' if '<=' in funcao else '='
        funcao = funcao.split(self.comp)
        self.result = funcao[1]

        self.prod = self.ax(funcao[0].split('+'), variaveis)

    def ax(self, lista, variaveis):
        res = {}
        for i in variaveis:
            res[i] = 0
        
        for i in lista:
            if i in variaveis:
                res[i] = 1
            else:
                n = ''
                for i2 in i:
                    if i2 in variaveis:
                        i = i2
                        break
                    else:
                        n += i2
                res[i] = 0 if n == '' else float(n)
        return res
    
    def mostrar(self):
        print([self.prod] + [self.comp] + [self.result])

class Tabela:
    def __init__(self, variaveis, funcoes):
        self.cabecalho = variaveis[:] + ['vf'+str(i+1) for i in range(len(funcoes))] + ['ld']
        self.linhas = []
        for i in range(len(funcoes)):
            self.linhas.append(self.linha(funcoes[i], i))
        self.espaco = self.calcularEspaco() + 2
    
    def linha(self, lista, pos):
        d = lista.prod.copy()
        for i in self.cabecalho[len(d):-1]:
            if float(i[2:]) == pos + 1:
                d[i] = 1 if lista.comp == '<=' else 0 if lista.comp == '=' else -1
            else:
                d[i] = 0
            d[i] = float(d[i])
        d['ld'] = lista.result
        return d
    
    def calcularEspaco(self):
        esp = 0
        for i in self.cabecalho:
            if len(i) > esp:
                esp = len(i)
        for i in self.linhas:
            for i2 in i.values():
                if len(str(i2)) > esp:
                    esp = len(str(i2))
        return esp
        
    def mostrar(self):
        for i in self.cabecalho:
            print(f'{i:>{self.espaco}}', end=f'{' | ' if i != 'ld' else '\n'}')
        print('-'*(len(self.cabecalho) * (3 + self.espaco) - 2))
        for i in self.linhas:
            for i2 in i.keys():
                try:
                    print(f'{float(i[i2]):>{self.espaco}}', end=f'{' | ' if i2 != 'ld' else '\n'}')
                except:
                    print(f'{i[i2]:>{self.espaco}}', end=f'{' | ' if i2 != 'ld' else '\n'}')
            # end try
        print('='*(len(self.cabecalho) * (3 + self.espaco) - 2))

