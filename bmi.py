#!/usr/bin/env python3
"""
BMI計算CLIツール
身長（cm）と体重（kg）を引数で受け取り、BMI値とカテゴリーを表示します。
"""

import argparse
import sys


def calculate_bmi(height_cm, weight_kg):
    """
    BMIを計算する

    Args:
        height_cm (float): 身長（cm）
        weight_kg (float): 体重（kg）

    Returns:
        float: BMI値
    """
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return bmi


def get_bmi_category(bmi):
    """
    BMI値からカテゴリーを判定する（WHO基準）

    Args:
        bmi (float): BMI値

    Returns:
        str: BMIカテゴリー
    """
    if bmi < 18.5:
        return "低体重 (Underweight)"
    elif 18.5 <= bmi < 25:
        return "普通体重 (Normal weight)"
    elif 25 <= bmi < 30:
        return "過体重 (Overweight)"
    else:
        return "肥満 (Obese)"


def main():
    parser = argparse.ArgumentParser(
        description='BMI（Body Mass Index）を計算します。',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
使用例:
  python bmi.py 170 65
  python bmi.py --height 175 --weight 70
        '''
    )

    parser.add_argument(
        'height',
        type=float,
        help='身長（cm）',
        nargs='?'
    )

    parser.add_argument(
        'weight',
        type=float,
        help='体重（kg）',
        nargs='?'
    )

    parser.add_argument(
        '--height',
        type=float,
        dest='height_opt',
        help='身長（cm）'
    )

    parser.add_argument(
        '--weight',
        type=float,
        dest='weight_opt',
        help='体重（kg）'
    )

    args = parser.parse_args()

    # 引数の優先順位: 位置引数 > オプション引数
    height = args.height if args.height is not None else args.height_opt
    weight = args.weight if args.weight is not None else args.weight_opt

    # 引数チェック
    if height is None or weight is None:
        parser.print_help()
        sys.exit(1)

    if height <= 0 or weight <= 0:
        print("エラー: 身長と体重は正の数でなければなりません。", file=sys.stderr)
        sys.exit(1)

    # BMI計算
    bmi = calculate_bmi(height, weight)
    category = get_bmi_category(bmi)

    # 結果表示
    print("=" * 40)
    print(f"身長: {height} cm")
    print(f"体重: {weight} kg")
    print(f"BMI: {bmi:.2f}")
    print(f"カテゴリー: {category}")
    print("=" * 40)


if __name__ == "__main__":
    main()
