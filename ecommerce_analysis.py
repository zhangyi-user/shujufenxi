import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import warnings
warnings.filterwarnings('ignore')

np.random.seed(42)
random.seed(42)

def generate_mock_data(num_records=5000):
    """生成模拟电商交易数据"""
    
    user_ids = [f'U{str(i).zfill(6)}' for i in range(1, 2001)]
    user_names = [f'用户{i}' for i in range(1, 2001)]
    member_levels = ['普通', '黄金', '钻石', '黑金']
    age_groups = ['18岁以下', '18-25岁', '26-35岁', '36-45岁', '46-55岁', '55岁以上']
    device_types = ['移动端', 'PC端']
    
    products = [
        'iPhone15', 'MacBook Pro', 'iPad Air', 'AirPods Pro', 'Apple Watch',
        '华为P60', '华为Mate60', '小米手机', '红米Note', 'OPPO Find',
        '联想ThinkPad', '戴尔 XPS', '惠普 Spectre', '华硕灵耀', '机械革命',
        '索尼A7M4', '佳能R6', '尼康Z8', '大疆无人机', 'GoPro',
        '耐克Air Max', '阿迪达斯Superstar', '优衣库T恤', 'ZARA连衣裙', 'H&M牛仔裤',
        'SK-II神仙水', '雅诗兰黛小棕瓶', '兰蔻小黑瓶', '资生堂红腰子', '欧莱雅抗皱',
        '美的空调', '格力空调', '海尔冰箱', '西门子洗衣机', '戴森吸尘器',
        'Switch OLED', 'PS5光驱版', 'Xbox Series X', 'Steam Deck', '罗技G502鼠标'
    ]
    
    product_category_map = {
        'iPhone15': '手机数码', 'MacBook Pro': '电脑办公', 'iPad Air': '手机数码', 
        'AirPods Pro': '手机数码', 'Apple Watch': '智能穿戴',
        '华为P60': '手机数码', '华为Mate60': '手机数码', '小米手机': '手机数码', 
        '红米Note': '手机数码', 'OPPO Find': '手机数码',
        '联想ThinkPad': '电脑办公', '戴尔 XPS': '电脑办公', '惠普 Spectre': '电脑办公', 
        '华硕灵耀': '电脑办公', '机械革命': '电脑办公',
        '索尼A7M4': '摄影器材', '佳能R6': '摄影器材', '尼康Z8': '摄影器材', 
        '大疆无人机': '摄影器材', 'GoPro': '摄影器材',
        '耐克Air Max': '服装鞋帽', '阿迪达斯Superstar': '服装鞋帽', '优衣库T恤': '服装鞋帽', 
        'ZARA连衣裙': '服装鞋帽', 'H&M牛仔裤': '服装鞋帽',
        'SK-II神仙水': '美妆护肤', '雅诗兰黛小棕瓶': '美妆护肤', '兰蔻小黑瓶': '美妆护肤', 
        '资生堂红腰子': '美妆护肤', '欧莱雅抗皱': '美妆护肤',
        '美的空调': '家用电器', '格力空调': '家用电器', '海尔冰箱': '家用电器', 
        '西门子洗衣机': '家用电器', '戴森吸尘器': '家用电器',
        'Switch OLED': '游戏娱乐', 'PS5光驱版': '游戏娱乐', 'Xbox Series X': '游戏娱乐', 
        'Steam Deck': '游戏娱乐', '罗技G502鼠标': '电脑办公'
    }
    
    channels = ['APP', '网页', '小程序']
    payment_methods = ['微信', '支付宝', '银行卡']
    order_status = ['已完成', '已取消', '已退货']
    
    customer_service_ids = [f'CS{str(i).zfill(3)}' for i in range(1, 21)]
    
    data = []
    start_date = datetime(2023, 1, 1)
    
    for _ in range(num_records):
        user_id = random.choice(user_ids)
        user_name = f'用户{random.randint(1, 2000)}'
        member_level = random.choice(member_levels)
        age_group = random.choice(age_groups)
        device_type = random.choice(device_types)
        product = random.choice(products)
        
        is_return = random.random() < 0.08
        quantity = -random.randint(1, 5) if is_return else random.randint(1, 10)
        
        unit_price = round(random.uniform(10, 10000), 2)
        
        base_amount = abs(quantity) * unit_price
        
        days_offset = random.randint(0, 364)
        transaction_date = start_date + timedelta(days=days_offset)
        
        hour = random.randint(0, 23)
        if hour < 6:
            time_period = '凌晨'
        elif hour < 9:
            time_period = '早上'
        elif hour < 12:
            time_period = '上午'
        elif hour < 14:
            time_period = '中午'
        elif hour < 18:
            time_period = '下午'
        elif hour < 22:
            time_period = '晚上'
        else:
            time_period = '深夜'
        
        channel = random.choice(channels)
        payment_method = random.choice(payment_methods)
        
        if is_return:
            order_status_choice = '已退货'
        else:
            order_status_choice = random.choices(
                order_status, 
                weights=[85, 10, 5],
                k=1
            )[0]
        
        if order_status_choice == '已完成':
            actual_amount = round(base_amount, 2)
        elif order_status_choice == '已退货':
            actual_amount = 0
        else:
            actual_amount = 0
        
        if random.random() < 0.02:
            actual_amount = round(base_amount * random.uniform(0.8, 1.2), 2)
        
        customer_service_id = random.choice(customer_service_ids)
        
        product_category = product_category_map.get(product, '其他')
        
        data.append({
            '用户ID': user_id,
            '用户姓名': user_name,
            '会员等级': member_level,
            '年龄段': age_group,
            '用户设备类型': device_type,
            '购买/退货项目': product,
            '商品类别': product_category,
            '购买/退货数量': quantity,
            '单价': unit_price,
            '实际支付金额': actual_amount,
            '交易日期': transaction_date.strftime('%Y-%m-%d'),
            '交易时段': time_period,
            '客服ID': customer_service_id,
            '购买渠道': channel,
            '支付方式': payment_method,
            '订单状态': order_status_choice
        })
    
    return pd.DataFrame(data)


def data_validation_and_correction(df):
    """数据验证与修正 - 修复Bug: 正确处理各种订单状态的金额"""
    
    df = df.copy()
    
    negative_qty_mask = df['购买/退货数量'] < 0
    df.loc[negative_qty_mask, '实际支付金额'] = 0
    
    cancelled_mask = df['订单状态'] == '已取消'
    df.loc[cancelled_mask, '实际支付金额'] = 0
    
    returned_mask = df['订单状态'] == '已退货'
    df.loc[returned_mask, '实际支付金额'] = 0
    
    df['计算金额'] = df['购买/退货数量'] * df['单价']
    df['计算金额'] = df['计算金额'].round(2)
    
    df['金额差异'] = abs(df['实际支付金额'] - df['计算金额'])
    
    mask_valid = (df['订单状态'] == '已完成') & (df['金额差异'] > 0.01) & (df['购买/退货数量'] > 0)
    df.loc[mask_valid, '实际支付金额'] = df.loc[mask_valid, '计算金额']
    
    df = df.drop(columns=['计算金额', '金额差异'])
    
    return df


def monthly_sales_summary(df):
    """月度销售总额汇总表 - 按购买渠道和用户设备类型"""
    
    valid_orders = df[df['订单状态'] == '已完成'].copy()
    
    valid_orders['月份'] = pd.to_datetime(valid_orders['交易日期']).dt.to_period('M')
    
    summary = valid_orders.groupby(['月份', '购买渠道', '用户设备类型'])['实际支付金额'].sum().reset_index()
    summary = summary.rename(columns={'实际支付金额': '月度销售额'})
    
    pivot_table = summary.pivot_table(
        index='月份',
        columns=['购买渠道', '用户设备类型'],
        values='月度销售额',
        aggfunc='sum'
    ).fillna(0)
    
    return summary, pivot_table


def weekly_sales_trend(df):
    """周度销售趋势表 - 按会员等级和支付方式 - 修复Bug 2: 只统计已完成订单"""
    
    valid_orders = df[df['订单状态'] == '已完成'].copy()
    
    valid_orders['交易日期'] = pd.to_datetime(valid_orders['交易日期'])
    valid_orders['周数'] = valid_orders['交易日期'].dt.isocalendar().week
    valid_orders['年份'] = valid_orders['交易日期'].dt.year
    valid_orders['周标签'] = valid_orders['年份'].astype(str) + '-W' + valid_orders['周数'].astype(str).str.zfill(2)
    
    summary = valid_orders.groupby(['周标签', '会员等级', '支付方式'])['实际支付金额'].sum().reset_index()
    summary = summary.rename(columns={'实际支付金额': '周度销售额'})
    
    pivot_table = summary.pivot_table(
        index='周标签',
        columns=['会员等级', '支付方式'],
        values='周度销售额',
        aggfunc='sum'
    ).fillna(0)
    
    return summary, pivot_table


def sales_structure_analysis(df):
    """销售结构分析 - 修复Bug 3: 添加商品类别分析"""
    
    valid_orders = df[df['订单状态'] == '已完成'].copy()
    total_amount = valid_orders['实际支付金额'].sum()
    
    channel_analysis = valid_orders.groupby('购买渠道')['实际支付金额'].sum().reset_index()
    channel_analysis['占比'] = (channel_analysis['实际支付金额'] / total_amount * 100).round(2)
    channel_analysis = channel_analysis.sort_values('实际支付金额', ascending=False)
    channel_analysis['累计占比'] = channel_analysis['占比'].cumsum()
    
    core_channels = channel_analysis[channel_analysis['累计占比'] <= 80]['购买渠道'].tolist()
    if len(core_channels) == 0:
        core_channels = [channel_analysis.iloc[0]['购买渠道']]
    
    category_analysis = valid_orders.groupby('商品类别')['实际支付金额'].sum().reset_index()
    category_analysis['占比'] = (category_analysis['实际支付金额'] / total_amount * 100).round(2)
    category_analysis = category_analysis.sort_values('实际支付金额', ascending=False)
    category_analysis['累计占比'] = category_analysis['占比'].cumsum()
    
    core_categories = category_analysis[category_analysis['累计占比'] <= 80]['商品类别'].tolist()
    if len(core_categories) == 0:
        core_categories = [category_analysis.iloc[0]['商品类别']]
    
    product_analysis = valid_orders.groupby('购买/退货项目')['实际支付金额'].sum().reset_index()
    product_analysis['占比'] = (product_analysis['实际支付金额'] / total_amount * 100).round(2)
    product_analysis = product_analysis.sort_values('实际支付金额', ascending=False)
    product_analysis['累计占比'] = product_analysis['占比'].cumsum()
    
    core_products = product_analysis[product_analysis['累计占比'] <= 80]['购买/退货项目'].tolist()
    if len(core_products) == 0:
        core_products = [product_analysis.iloc[0]['购买/退货项目']]
    
    return {
        'channel_analysis': channel_analysis,
        'category_analysis': category_analysis,
        'product_analysis': product_analysis,
        'core_channels': core_channels,
        'core_categories': core_categories,
        'core_products': core_products,
        'total_amount': total_amount
    }


def customer_service_performance_analysis(df):
    """客服绩效分析 - 修复Bug 4: 贡献度计算口径一致性问题
    
    问题说明：原代码中Top3客服贡献度分母为VIP订单总额，但输出时容易造成误解
    修复方案：
    1. 计算所有客服的贡献度（基于VIP订单总额）
    2. 同时提供基于全部订单的贡献度作为参考
    3. 输出时明确标注口径
    """
    
    valid_orders = df[df['订单状态'] == '已完成'].copy()
    
    total_all_amount = valid_orders['实际支付金额'].sum()
    
    vip_orders = valid_orders[
        (valid_orders['会员等级'].isin(['钻石', '黑金'])) & 
        (valid_orders['实际支付金额'] > 500)
    ].copy()
    
    total_vip_amount = vip_orders['实际支付金额'].sum()
    
    cs_vip_performance = vip_orders.groupby('客服ID')['实际支付金额'].sum().reset_index()
    cs_vip_performance = cs_vip_performance.sort_values('实际支付金额', ascending=False)
    
    cs_all_performance = valid_orders.groupby('客服ID')['实际支付金额'].sum().reset_index()
    cs_all_performance = cs_all_performance.sort_values('实际支付金额', ascending=False)
    
    cs_vip_performance['VIP贡献度'] = (cs_vip_performance['实际支付金额'] / total_vip_amount * 100).round(2)
    
    cs_all_performance['全部订单贡献度'] = (cs_all_performance['实际支付金额'] / total_all_amount * 100).round(2)
    
    top3_cs = cs_vip_performance.head(3).copy()
    top3_cs = top3_cs.rename(columns={'实际支付金额': 'VIP销售额'})
    
    top3_with_all = top3_cs.merge(
        cs_all_performance[['客服ID', '实际支付金额', '全部订单贡献度']], 
        on='客服ID', 
        how='left'
    )
    top3_with_all = top3_with_all.rename(columns={'实际支付金额': '全部销售额'})
    
    return {
        'top3_cs': top3_with_all,
        'total_vip_amount': total_vip_amount,
        'total_all_amount': total_all_amount,
        'all_cs_vip_performance': cs_vip_performance,
        'all_cs_all_performance': cs_all_performance
    }


def age_group_analysis(df):
    """各年龄段消费偏好分析"""
    
    valid_orders = df[df['订单状态'] == '已完成'].copy()
    
    age_analysis = valid_orders.groupby('年龄段').agg({
        '实际支付金额': ['sum', 'mean', 'count'],
        '用户ID': 'nunique'
    }).reset_index()
    
    age_analysis.columns = ['年龄段', '总消费额', '人均消费额', '订单数', '用户数']
    age_analysis['人均消费额'] = age_analysis['人均消费额'].round(2)
    
    age_order = ['18岁以下', '18-25岁', '26-35岁', '36-45岁', '46-55岁', '55岁以上']
    age_analysis['排序'] = age_analysis['年龄段'].apply(lambda x: age_order.index(x) if x in age_order else 99)
    age_analysis = age_analysis.sort_values('排序').drop('排序', axis=1)
    
    channel_preference = valid_orders.groupby(['年龄段', '购买渠道'])['实际支付金额'].sum().unstack(fill_value=0)
    
    return {
        'age_analysis': age_analysis,
        'channel_preference': channel_preference
    }


def main():
    print("=" * 60)
    print("电商平台用户行为与销售数据分析系统")
    print("=" * 60)
    
    print("\n[步骤1] 生成模拟数据...")
    df = generate_mock_data(5000)
    print(f"生成数据记录数: {len(df)}")
    print(f"数据时间范围: {df['交易日期'].min()} 至 {df['交易日期'].max()}")
    
    print("\n[步骤2] 数据验证与修正...")
    df = data_validation_and_correction(df)
    print("数据验证与修正完成")
    
    df.to_csv('原始数据_清洗后.csv', index=False, encoding='utf-8-sig')
    print("清洗后的数据已保存至: 原始数据_清洗后.csv")
    
    print("\n[步骤3] 月度销售总额汇总表...")
    monthly_summary, monthly_pivot = monthly_sales_summary(df)
    monthly_summary.to_csv('月度销售总额汇总表.csv', index=False, encoding='utf-8-sig')
    print("月度销售汇总表已保存至: 月度销售总额汇总表.csv")
    print(f"\n月度销售汇总表(部分):\n{monthly_summary.head(10)}")
    
    print("\n[步骤4] 周度销售趋势表...")
    weekly_summary, weekly_pivot = weekly_sales_trend(df)
    weekly_summary.to_csv('周度销售趋势表.csv', index=False, encoding='utf-8-sig')
    print("周度销售趋势表已保存至: 周度销售趋势表.csv")
    print(f"\n周度销售汇总表(部分):\n{weekly_summary.head(10)}")
    
    print("\n[步骤5] 销售结构分析...")
    sales_structure = sales_structure_analysis(df)
    print(f"\n各购买渠道占比:")
    print(sales_structure['channel_analysis'])
    print(f"\n核心购买渠道(贡献80%销售额): {sales_structure['core_channels']}")
    print(f"\n商品类别销售占比:")
    print(sales_structure['category_analysis'])
    print(f"\n核心商品类别(贡献80%销售额): {sales_structure['core_categories']}")
    print(f"\nTop10商品销售排名:")
    print(sales_structure['product_analysis'].head(10))
    print(f"\n核心商品(贡献80%销售额): {len(sales_structure['core_products'])} 个商品")
    
    sales_structure['channel_analysis'].to_csv('销售结构分析_渠道.csv', index=False, encoding='utf-8-sig')
    sales_structure['category_analysis'].to_csv('销售结构分析_商品类别.csv', index=False, encoding='utf-8-sig')
    sales_structure['product_analysis'].to_csv('销售结构分析_商品.csv', index=False, encoding='utf-8-sig')
    
    print("\n[步骤6] 客服绩效分析...")
    cs_performance = customer_service_performance_analysis(df)
    print(f"\n全部订单销售总额: {cs_performance['total_all_amount']:,.2f} 元")
    print(f"高价值用户(VIP)专属服务消费总额: {cs_performance['total_vip_amount']:,.2f} 元")
    print(f"\nTop3客服排名(VIP订单维度):")
    print(cs_performance['top3_cs'].to_string(index=False))
    print(f"\n说明: VIP贡献度 = 客服VIP销售额 / 全部VIP订单总额")
    print(f"      全部订单贡献度 = 客服全部销售额 / 全部订单总额")
    
    cs_performance['top3_cs'].to_csv('客服绩效_Top3.csv', index=False, encoding='utf-8-sig')
    cs_performance['all_cs_vip_performance'].to_csv('客服绩效_VIP订单.csv', index=False, encoding='utf-8-sig')
    cs_performance['all_cs_all_performance'].to_csv('客服绩效_全部订单.csv', index=False, encoding='utf-8-sig')
    
    print("\n[步骤7] 年龄段消费偏好分析...")
    age_analysis = age_group_analysis(df)
    print(f"\n各年龄段消费统计:")
    print(age_analysis['age_analysis'].to_string(index=False))
    
    age_analysis['age_analysis'].to_csv('年龄段消费偏好.csv', index=False, encoding='utf-8-sig')
    age_analysis['channel_preference'].to_csv('年龄段渠道偏好.csv', encoding='utf-8-sig')
    
    print("\n" + "=" * 60)
    print("所有分析任务完成！")
    print("=" * 60)
    
    return df, {
        'monthly': (monthly_summary, monthly_pivot),
        'weekly': (weekly_summary, weekly_pivot),
        'sales_structure': sales_structure,
        'cs_performance': cs_performance,
        'age_analysis': age_analysis
    }


if __name__ == '__main__':
    results = main()
