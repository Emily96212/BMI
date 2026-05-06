def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    height_m = height_cm / 100
    if height_m <= 0:
        raise ValueError("身高必須大於零。")
    return weight_kg / (height_m ** 2)


def health_advice(bmi: float) -> str:
    if bmi < 18.5:
        return "體重過輕，建議增加營養攝取並維持規律運動。"
    elif bmi < 24:
        return "體重正常，請繼續保持均衡飲食與運動習慣。"
    elif bmi < 27:
        return "體重略重，建議注意飲食並增加有氧運動。"
    elif bmi < 30:
        return "輕度肥胖，建議改善飲食結構並維持規律運動。"
    elif bmi < 35:
        return "中度肥胖，請尋求專業醫師建議並開始瘦身計畫。"
    else:
        return "重度肥胖，建議儘速諮詢醫療專業人員。"


def main() -> None:
    print("BMI 計算機")
    try:
        height_cm = float(input("請輸入身高（公分）："))
        weight_kg = float(input("請輸入體重（公斤）："))
        bmi = calculate_bmi(weight_kg, height_cm)
        print(f"您的 BMI 為：{bmi:.2f}")
        print(health_advice(bmi))
    except ValueError as exc:
        print(f"輸入錯誤：{exc}")


if __name__ == "__main__":
    main()
