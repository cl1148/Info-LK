class Knoten:
    def __init__(self, inhalt):
        self.inhalt = inhalt
        self.rechts = None
        self.links = None
class AVL_Baum:    
    def __init__(self):
        self.baum = None
    def istleer(self):
        return self.baum == None
    def einfuegen(self, el):
        self.baum = self._einf(self.baum,el)
    def _einf(self, baum, el):
        if not baum:             return Knoten(el)
        elif baum.inhalt == el:  return baum
        elif baum.inhalt < el:   baum.rechts = self._einf(baum.rechts,el)
        else:                    baum.links= self._einf(baum.links,el)
        baum = self._mkavl(baum) #das ist neu im Vergleich zum Suchbaum
        return baum
    def _mkavl (self,baum):
        if baum is not None:
            balance=self._balance(baum)            
            if balance < -1: #Linksrot
                if self._balance(baum.rechts) <= 0: #kein VZW: Einfachrot
                    baum = self._lrot(baum)
                else:
                    baum = self._rlrot(baum)
            elif balance > 1:
                if self._balance(baum.links) >= 0:
                    baum = self._rrot(baum)
                else:
                    baum = self._lrrot(baum)
        return baum

    def _balance(self,baum):
        balance= self._hoehe(baum.links)-self._hoehe(baum.rechts)
        return balance
    
    def hoehe(self):        
        return self._hoehe(self.baum)
    def _hoehe(self, baum):
        if not baum: return 0
        else:  return 1 + max(self._hoehe(baum.rechts),self._hoehe(baum.links))
        
    def _lrot (self,baum):
        print("Linksrot")
        tmp1 = baum.rechts
        tmp2 = tmp1.links
        baum.rechts = tmp2
        tmp1.links = baum
        baum=tmp1
        return baum
    
    def _rrot (self,baum):
        print("Rechtsrot")
        tmp1 = baum.links
        tmp2 = tmp1.rechts
        baum.links = tmp2
        tmp1.rechts = baum
        baum=tmp1
        return baum

    def _rlrot (self,baum):
        print("Rechts-Linksrot")
        baum.rechts = self._rrot(baum.rechts)
        return self._lrot(baum)

    def _lrrot (self,baum):
        print("Links-Rechtsrot")
        baum.links = self._lrot(baum.links)
        return self._rrot(baum)

    def show (self):
        if self.baum : self._showtree (self.baum, 0)
        else         : print("-Leer")

    def _showtree (self, baum, h):
        if baum:
           self._showtree (baum.rechts,h+1)
           for i in range (h) : print("\t", end=' ')
           print(str (baum.inhalt) + " --< ")
           self._showtree (baum.links,h+1)
        else :
           for i in range (h) : print("\t", end=' ')
           print("-Leer")

"""
if __name__=="__main__":
    b= AVL_Baum()
    li1=[7,6,9,8,10,11]
    for el in li1:
        b.einfuegen(el)
        print("eingefügt wurde: ",el)
    b.show()
"""   

test = AVL_Baum()
for val in [30,10,20]:
    test.einfuegen(val)
    print("eingefügt wurde: ",val)

test.show()