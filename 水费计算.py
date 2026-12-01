import sys


def calc_fee(used):
    if used <= 15:
        fee = used * 3.5
    elif used <= 25:
        fee = 15 * 3.5 + (used - 15) * 4.6
    else:
        fee = 15 * 3.5 + 10 * 4.6 + (used - 25) * 6.0
    return fee


def print_bill(user_id, used):
    print(f"{user_id} {used:.2f} {calc_fee(used):.2f}")


def main():
    # 将标准输入包装成迭代器，完美适配 PyCharm 和 OJ 系统
    input_lines = sys.stdin

    try:
        # 读取第一行（住户数）
        first_line = next(input_lines).strip()
        if not first_line:
            return
        n = int(first_line)

        total_fee = 0.0
        max_used = -1.0
        max_id = -1
        print("")
        print("户号 用水量(吨) 水费(元)")

        # 循环读取 n 行
        for _ in range(n):
            line = next(input_lines).strip()
            if not line:
                continue

            parts = line.split()
            user_id = int(parts[0])
            used = float(parts[1])

            print_bill(user_id, used)
            total_fee += calc_fee(used)

            # 找用水最多，并列取较小户号
            if used > max_used:
                max_used = used
                max_id = user_id
            elif used == max_used and user_id < max_id:
                max_id = user_id

        # 计算平均水费并输出
        average_fee = total_fee / n
        print(f"合计水费：{total_fee:.2f} 元")
        print(f"平均水费：{average_fee:.2f} 元")
        print(f"用水最多：{max_id} 号 ({max_used:.2f} 吨)")

    except StopIteration:
        # 当输入结束时触发，安全退出
        pass
    except Exception as e:
        # 调试用：如果出现其他错误打印出来
        print(f"发生错误: {e}")


if __name__ == '__main__':
    main()