
while True:
   
    try:
        nilai = int(input("Masukkan nilai ulanganmu (0-100): "))
        if not (0 <= nilai <= 100):
             print("Nilai harus antara 0 sampai 100. Silakan coba lagi.")
             continue

    except ValueError:
        print("Input tidak valid.")
        continue

    if nilai == 100:
        print("Nilaimu A+ GOOD!")
    elif nilai >= 90:
        print("Nilaimu A, anda lulus.")
    elif nilai >= 80:
        print("Nilaimu B, anda lulus.")
    elif nilai >= 70:
        print("Nilaimu C, anda tidak lulus.")
    elif nilai >= 60:
        print("Nilaimu D, anda tidak lulus. Belajar lagi!")

    tanya_lagi = input("\nApakah Anda ingin memasukkan nilai lain? (y/n): ").strip().lower()

    if tanya_lagi != 'y':
        print("Terima kasih.")
        break