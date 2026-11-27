import math 

def hesaplama(yillik_talep,sabit_maliyet,elde_tutma_maliyeti):

    hesaplama=(2*yillik_talep*sabit_maliyet)/elde_tutma_maliyeti
    sonuc=math.sqrt(hesaplama)
    return sonuc

def yillik_siparis_sayisi(yillik_talep,eoq):
    sonuc=math.ceil(yillik_talep/eoq)
    return sonuc

def siparis_araligi(siparis_sayisi):
    sonuc=math.ceil(365/siparis_sayisi)
    return sonuc

while True:
        try:
            yillik_talep=float(input("Lütfen yıllık talep miktarını giriniz: "))
            sabit_maliyet=float(input("Lütfen sabit maliyet fiyatını giriniz: "))
            elde_tutma_maliyeti=float(input("Lütfen elde tutma maliyet fiyatını giriniz: "))
        except ValueError:
            print("Sayı girmeniz gerekiyor.")
        else:
            if yillik_talep>0 and sabit_maliyet>0 and elde_tutma_maliyeti>0:

                hesaplanmis_eoq=hesaplama(yillik_talep,sabit_maliyet,elde_tutma_maliyeti)
                yillik_siparis=yillik_siparis_sayisi(yillik_talep,hesaplanmis_eoq)
                
                print(f"EOQ miktarı:{hesaplanmis_eoq:.2f}")
                print(f"Yıllık sipariş sayısı:{yillik_siparis}")
                print(f"siparişler {siparis_araligi(yillik_siparis)} günde bir verilmelidir.")

                break

            else:
                print("Geçersiz bir değer girdiniz.") 

