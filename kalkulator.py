def kalkulator() :

    print(" Kalkulator aktif!")

    one = int(input("masukkan angka pertama = "))
    two = int(input('masukkan angka kedua = '))
    konversi = input('mau diapakan angka tersebut? (+,-,x,:) = ')

    if konversi == '+' :
        hasil = (one+two)
        print("Hasil =",hasil)

    elif konversi == '-' :
        hasil = (one-two)
        print("Hasil =",hasil)

    elif konversi == 'x':
        hasil = (one*two)
        print("Hasil =",hasil)

    elif konversi == ':':
        hasil = (one/two)
        print("Hasil =",hasil)

    else:
         print("Tanda Konversi tidak valid! Gunakan +, -, +, atau : ")

kalkulator()