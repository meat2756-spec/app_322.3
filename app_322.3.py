import gradio as gr
import math


def calculate_dues(total_amount, num_people, tip_percentage):
    """
    총 금액, 인원 수, 팁 비율을 입력받아 1인당 금액과 전체 금액을 계산합니다.
    """
    # 1. 팁이 포함된 이론상 총 금액 계산 (소수점 버림)
    total_with_tip = math.floor(total_amount * (1 + tip_percentage / 100))

    # 2. 인원 수로 나누어 1인당 기본 금액 계산
    if num_people > 0:
        per_person_raw = total_with_tip / num_people
        # 3. 100단위에서 반올림 (1000단위로 맞춤)
        # 예: 12500 -> 13000 / 12400 -> 12000
        per_person_rounded = round(per_person_raw, -3)
    else:
        per_person_rounded = 0

    return per_person_rounded, total_with_tip


# Gradio 인터페이스 설정
def main():
    # 입력 컴포넌트 구성
    inputs = [
        gr.Number(label="총 금액(원)", value=0),
        gr.Number(label="인원 수(명)", value=1, precision=0),
        gr.Slider(label="팁/서비스 비율(%)", minimum=0, maximum=20, step=1, value=0)
    ]

    # 출력 컴포넌트 구성
    outputs = [
        gr.Number(label="1인당 금액(원) - 100단위 반올림"),
        gr.Number(label="팁 포함 총 금액(원)")
    ]

    # 앱 생성 및 레이아웃 설정
    demo = gr.Interface(
        fn=calculate_dues,
        inputs=inputs,
        outputs=outputs,
        title="모임 회비 관리 계산기",
        description="총 금액과 팁 비율을 입력하여 1인당 부담금을 계산하세요.",
        flagging_mode="never"
    )

    demo.launch(server_name="0.0.0.0", server_port=8080, inline=False)


if __name__ == "__main__":
    main()