"""====================================================================
宠物管家 🐾 —— 终端版
功能：体重记录 / 驱虫提醒 / 心情日志 / 存粮管理 / 零食记录
===================================================================="""

import json
import os
from datetime import datetime, date

# ====================================================================
# 数据文件路径
# ====================================================================
DATA_FILE = os.path.join(os.path.dirname(__file__), "pet_data.json")


# ====================================================================
# 第1步：数据层 —— 读/写 JSON 文件
# ====================================================================

def load_data():
    """从 JSON 文件读取全部数据"""
    if not os.path.exists(DATA_FILE):
        # 第一次运行，创建默认数据
        return get_default_data()
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    """把全部数据保存到 JSON 文件"""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_default_data():
    """第一次使用时，预填三只宝贝的信息"""
    return {
        "pets": {
            "雪纳瑞": {
                "species": "狗",
                "gender": "公",
                "birthday": "2024-05",
                "weight_unit": "斤",
                "weight_history": [],
                "deworm_history": [],
                "mood_logs": []
            },
            "狸花加白": {
                "species": "猫",
                "gender": "公",
                "birthday": "2021",
                "weight_unit": "斤",
                "weight_history": [],
                "deworm_history": [],
                "mood_logs": []
            },
            "白底三花": {
                "species": "猫",
                "gender": "母",
                "birthday": "2021",
                "weight_unit": "斤",
                "weight_history": [],
                "deworm_history": [],
                "mood_logs": []
            }
        },
        "food_storage": [],
        "snacks": []
    }


# ====================================================================
# 第2步：工具函数 —— 小帮手
# ====================================================================

def today_str():
    """返回今天的日期字符串，如 '2025-05-11'"""
    return date.today().isoformat()


def pick_pet(pets_dict, prompt="选一只宝贝"):
    """让用户从宠物列表里选一个，返回名字"""
    names = list(pets_dict.keys())
    print(f"\n{prompt}：")
    for i, name in enumerate(names, 1):
        info = pets_dict[name]
        print(f"  {i}. {name}（{info['species']}，{info['gender']}）")
    while True:
        try:
            choice = input(f"  请输入编号 (1-{len(names)})：").strip()
            idx = int(choice) - 1
            if 0 <= idx < len(names):
                return names[idx]
            print(f"  ❌ 请输入1到{len(names)}之间的数字")
        except ValueError:
            print("  ❌ 请输入数字")


# ====================================================================
# 第3步：各项功能
# ====================================================================

def show_pets(data):
    """功能1：查看宠物档案"""
    pets = data["pets"]
    print("\n" + "=" * 40)
    print("        🐾 宠物档案")
    print("=" * 40)
    for name, info in pets.items():
        emoji = "🐶" if info["species"] == "狗" else "🐱"
        gender_cn = "男孩子" if info["gender"] == "公" else "女孩子"
        print(f"  {emoji} {name}（{gender_cn}{info['species']}）")
        print(f"     生日：{info['birthday']}")
        # 显示最新体重
        if info["weight_history"]:
            last = info["weight_history"][-1]
            print(f"     最新体重：{last['weight']}{info['weight_unit']}（{last['date']}）")
        else:
            print(f"     体重：还没称过")
        # 显示最近驱虫
        if info["deworm_history"]:
            last_d = info["deworm_history"][-1]
            print(f"     上次驱虫：{last_d['date']}")
        else:
            print(f"     驱虫记录：暂无")
        print()


def add_weight(data):
    """功能2：记录体重"""
    pet_name = pick_pet(data["pets"], "选谁称体重")
    pet = data["pets"][pet_name]

    print(f"\n⚖️  记录 {pet_name} 的体重")
    while True:
        try:
            w = input(f"  体重（{pet['weight_unit']}）：").strip()
            weight = float(w)
            if weight <= 0:
                print("  ❌ 体重得是正数")
                continue
            break
        except ValueError:
            print("  ❌ 请输入数字，比如 10.5")

    today = today_str()
    pet["weight_history"].append({
        "date": today,
        "weight": weight
    })
    save_data(data)
    print(f"  ✅ {pet_name} {today} 的体重已记录：{weight}{pet['weight_unit']}")


def show_weight_history(data):
    """功能2续：查看体重历史"""
    pet_name = pick_pet(data["pets"], "看谁的体重历史")
    pet = data["pets"][pet_name]
    history = pet["weight_history"]

    print(f"\n⚖️  {pet_name} 的体重记录")
    if not history:
        print("  还没有记录，先去称一次吧")
        return

    print(f"  {'日期':<14} {'体重':>6}")
    print("  " + "-" * 22)
    for entry in history:
        print(f"  {entry['date']:<14} {entry['weight']:>6}{pet['weight_unit']}")
    print(f"\n  共 {len(history)} 条记录")


def add_deworm(data):
    """功能3：记录驱虫"""
    pet_name = pick_pet(data["pets"], "谁做了驱虫")
    pet = data["pets"][pet_name]

    today = today_str()
    pet["deworm_history"].append({"date": today})
    save_data(data)
    print(f"  ✅ {pet_name} 已记录驱虫（{today}）")


def show_deworm_status(data):
    """功能3续：查看驱虫状态和下月提醒"""
    pets = data["pets"]

    print(f"\n{'=' * 40}")
    print("        💊 驱虫状态")
    print("=" * 40)

    for name, info in pets.items():
        emoji = "🐶" if info["species"] == "狗" else "🐱"
        if not info["deworm_history"]:
            print(f"  {emoji} {name}：还没有驱虫记录 ⚠️")
            continue

        last = info["deworm_history"][-1]
        last_date = datetime.strptime(last["date"], "%Y-%m-%d").date()
        days_passed = (date.today() - last_date).days

        if days_passed >= 30:
            status = "🔴 已过30天，该驱虫了！"
        elif days_passed >= 25:
            status = "🟡 快到30天了"
        else:
            days_left = 30 - days_passed
            status = f"🟢 还有{days_left}天"

        print(f"  {emoji} {name}：上次 {last['date']}（{days_passed}天前）{status}")


def add_mood_log(data):
    """功能4：记录每日心情"""
    pet_name = pick_pet(data["pets"], "谁今天有心情要记")
    pet = data["pets"][pet_name]

    print(f"\n📝 记录 {pet_name} 今天的心情")
    mood = input("  心情（如：开心/懒/调皮）：").strip()
    behavior = input("  行为（如：追尾巴/睡一天/拆家）：").strip()
    today = today_str()

    pet["mood_logs"].append({
        "date": today,
        "mood": mood,
        "behavior": behavior
    })
    save_data(data)
    print(f"  ✅ {pet_name} {today} 的心情已记录")


def show_mood_logs(data):
    """功能4续：查看心情日志"""
    pet_name = pick_pet(data["pets"], "看谁的心情日记")
    pet = data["pets"][pet_name]
    logs = pet["mood_logs"]

    print(f"\n📝 {pet_name} 的心情日记")
    if not logs:
        print("  还没有记录")
        return

    # 从新到旧显示
    for entry in reversed(logs):
        print(f"  [{entry['date']}] 心情：{entry['mood']} ｜ 行为：{entry['behavior']}")
    print(f"  共 {len(logs)} 条记录")


def add_food(data):
    """功能5：添加存粮记录"""
    print(f"\n🍚 添加存粮记录")

    food_brand = input("  品牌：").strip()
    food_type = input("  类型（如：猫粮/狗粮/罐头）：").strip()
    purchase_date = input("  购买日期 (YYYY-MM-DD)：").strip()
    expiry_date = input("  保质期 (YYYY-MM-DD)：").strip()

    while True:
        try:
            remaining = float(input("  余量（斤）：").strip())
            break
        except ValueError:
            print("  ❌ 请输入数字")

    data["food_storage"].append({
        "brand": food_brand,
        "type": food_type,
        "purchase_date": purchase_date,
        "expiry_date": expiry_date,
        "remaining": remaining,
        "unit": "斤"
    })
    save_data(data)
    print(f"  ✅ 已记录 {food_brand} {food_type}，余量 {remaining}斤")


def show_food(data):
    """功能5续：查看存粮"""
    foods = data["food_storage"]
    if not foods:
        print("\n🍚 存粮记录：暂无")
        return

    print(f"\n{'=' * 40}")
    print("        🍚 存粮清单")
    print("=" * 40)
    for i, f in enumerate(foods, 1):
        print(f"  {i}. {f['brand']} - {f['type']}")
        print(f"     购买：{f['purchase_date']} ｜ 过期：{f['expiry_date']}")
        print(f"     余量：{f['remaining']}{f['unit']}")
        print()


def add_snack(data):
    """功能6：添加零食记录"""
    print(f"\n🍗 记录零食")

    brand = input("  品牌：").strip()
    snack_type = input("  类型（如：鸡肉干/冻干）：").strip()
    reactions = input("  谁喜欢？吃后啥反应？（如：雪纳瑞 疯狂，狸花加白 一般）：").strip()

    data["snacks"].append({
        "brand": brand,
        "type": snack_type,
        "notes": reactions,
        "date": today_str()
    })
    save_data(data)
    print(f"  ✅ 已记录 {brand} {snack_type}")


def show_snacks(data):
    """功能6续：查看零食记录"""
    snacks = data["snacks"]
    if not snacks:
        print("\n🍗 零食记录：暂无")
        return

    print(f"\n{'=' * 40}")
    print("        🍗 零食记录")
    print("=" * 40)
    for i, s in enumerate(snacks, 1):
        print(f"  {i}. {s['brand']} - {s['type']}")
        print(f"     日志：{s['notes']}（{s['date']}）")
        print()


# ====================================================================
# 第4步：主菜单
# ====================================================================

def show_menu():
    """打印主菜单"""
    print()
    print("=" * 40)
    print("        🐾 宠物管家 v1.0")
    print("=" * 40)
    print("  1. 📋 宠物档案")
    print("  2. ⚖️  称重记录")
    print("  3. 💊 驱虫管理")
    print("  4. 📝 心情日志")
    print("  5. 🍚 存粮管理")
    print("  6. 🍗 零食记录")
    print("  --------------------------------")
    print("  0. 🚪 退出")
    print("=" * 40)


def main():
    """程序主入口"""
    data = load_data()

    while True:
        show_menu()
        choice = input("  请选择功能：").strip()

        if choice == "1":
            show_pets(data)

        elif choice == "2":
            print("\n" + "=" * 40)
            print("         ⚖️  称重管理")
            print("=" * 40)
            print("  1. 记录体重")
            print("  2. 查看历史")
            print("  0. 返回")
            sub = input("  请选择：").strip()
            if sub == "1":
                add_weight(data)
            elif sub == "2":
                show_weight_history(data)

        elif choice == "3":
            print("\n" + "=" * 40)
            print("         💊 驱虫管理")
            print("=" * 40)
            print("  1. 记录驱虫")
            print("  2. 查看状态")
            print("  0. 返回")
            sub = input("  请选择：").strip()
            if sub == "1":
                add_deworm(data)
            elif sub == "2":
                show_deworm_status(data)

        elif choice == "4":
            print("\n" + "=" * 40)
            print("         📝 心情日志")
            print("=" * 40)
            print("  1. 写心情")
            print("  2. 看日记")
            print("  0. 返回")
            sub = input("  请选择：").strip()
            if sub == "1":
                add_mood_log(data)
            elif sub == "2":
                show_mood_logs(data)

        elif choice == "5":
            print("\n" + "=" * 40)
            print("         🍚 存粮管理")
            print("=" * 40)
            print("  1. 添加存粮")
            print("  2. 查看清单")
            print("  0. 返回")
            sub = input("  请选择：").strip()
            if sub == "1":
                add_food(data)
            elif sub == "2":
                show_food(data)

        elif choice == "6":
            print("\n" + "=" * 40)
            print("         🍗 零食记录")
            print("=" * 40)
            print("  1. 记录零食")
            print("  2. 查看记录")
            print("  0. 返回")
            sub = input("  请选择：").strip()
            if sub == "1":
                add_snack(data)
            elif sub == "2":
                show_snacks(data)

        elif choice == "0":
            print("\n  👋 拜拜，宝贝们要开开心心的！")
            break

        else:
            print("  ❌ 看不懂，请输入 0-6 的数字")

        input("\n  按 Enter 继续...")


# ====================================================================
# 启动
# ====================================================================
if __name__ == "__main__":
    main()
