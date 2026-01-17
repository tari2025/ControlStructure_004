percentage = float(input("Masukkan Persentase Nilai Siswa : "))

if percentage >= 90:
    print("Excellent Performance")
elif percentage >= 80:
    print("Very Good Performance")
elif percentage >= 70: 
    print("Good Performance")
elif percentage >= 60:
    print("Avarage Performance")
else:
    print("Needs Improvment")