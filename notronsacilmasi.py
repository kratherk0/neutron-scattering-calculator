import math

def son_enerjiyi_hesapla(kutle_numarasi_A, sacilma_acisi_theta):
 
    baslangic_enerjisi = 1.0
    
    theta_radyan = math.radians(sacilma_acisi_theta)
    
    if kutle_numarasi_A < 1:
        print("Hata: Kutle numarasi A, 1 veya daha buyuk olmalidir.")
        return None
    
    sin_theta = math.sin(theta_radyan)
    cos_theta = math.cos(theta_radyan)
    
    karekok_ici = (kutle_numarasi_A ** 2) - (sin_theta ** 2)
    
    if karekok_ici < 0:
        print("Hata: Verilen aci ve kutle icin gecersiz sacilma kinematigi.")
        return None
        
    karekok_terimi = math.sqrt(karekok_ici)
    
    pay = cos_theta + karekok_terimi
    payda = kutle_numarasi_A + 1
    
    enerji_orani = (pay / payda) ** 2
    
    son_enerji = baslangic_enerjisi * enerji_orani
    
    return son_enerji

def main():
    print("--- Notron Sacilma Enerjisi Hesaplayici ---")
    print("Baslangic Notron Enerjisi 1 MeV olarak ayarlandi.")
    print("------------------------------------------")
    
    try:
    
        input_A = input("Hedefin Kutle Numarasini (A) girin: ")
        input_theta = input("Sacilma Acisini (Theta) derece cinsinden girin: ")
        
        A = float(input_A)
        theta = float(input_theta)
        
        sonuc = son_enerjiyi_hesapla(A, theta)
        
        if sonuc is not None:
            print("\n------------------------------------------")
            print(f"Hedef Kutle Numarasi (A) : {A}")
            print(f"Sacilma Acisi            : {theta} derece")
            print(f"Son Notron Enerjisi      : {sonuc:.6f} MeV")
            print("------------------------------------------")
            
    except ValueError:
        print("\nHata: Lutfen A ve Theta icin gecerli sayisal degerler girin.")
    except Exception as e:
        print(f"\nBeklenmeyen bir hata olustu: {e}")

if __name__ == "__main__":
    main()