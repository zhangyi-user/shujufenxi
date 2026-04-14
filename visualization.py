import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def create_monthly_trend_chart():
    """创建月度销售趋势折线图"""
    
    df = pd.read_csv('原始数据_清洗后.csv')
    valid_orders = df[df['订单状态'] == '已完成'].copy()
    
    valid_orders['交易日期'] = pd.to_datetime(valid_orders['交易日期'])
    valid_orders['月份'] = valid_orders['交易日期'].dt.to_period('M')
    
    monthly_sales = valid_orders.groupby('月份')['实际支付金额'].sum()
    monthly_orders = valid_orders.groupby('月份')['实际支付金额'].count()
    
    fig, ax1 = plt.subplots(figsize=(14, 7))
    
    color1 = '#2E86AB'
    ax1.set_xlabel('月份', fontsize=12)
    ax1.set_ylabel('月度销售额 (元)', color=color1, fontsize=12)
    line1 = ax1.plot(range(1, 13), monthly_sales.values / 1e6, 
                     color=color1, marker='o', linewidth=2.5, markersize=8, label='月度销售额')
    ax1.tick_params(axis='y', labelcolor=color1)
    ax1.set_xticks(range(1, 13))
    ax1.set_xticklabels([f'{i}月' for i in range(1, 13)])
    
    ax2 = ax1.twinx()
    color2 = '#E94F37'
    ax2.set_ylabel('月度订单量', color=color2, fontsize=12)
    line2 = ax2.plot(range(1, 13), monthly_orders.values, 
                     color=color2, marker='s', linewidth=2.5, markersize=8, linestyle='--', label='月度订单量')
    ax2.tick_params(axis='y', labelcolor=color2)
    
    ax1.axvspan(10.5, 11.5, alpha=0.2, color='gold', label='双11大促')
    ax1.axvspan(5.5, 6.5, alpha=0.2, color='lightgreen', label='618大促')
    
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=10)
    
    plt.title('2023年电商平台月度销售趋势与订单量分析\n（双轴折线图）', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('可视化_月度销售趋势折线图.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    print("月度销售趋势折线图已保存: 可视化_月度销售趋势折线图.png")
    return monthly_sales, monthly_orders


def create_age_member_channel_visualization():
    """创建用户属性分布可视化 - 修复Bug 5: 替代桑基图"""
    
    df = pd.read_csv('原始数据_清洗后.csv')
    valid_orders = df[df['订单状态'] == '已完成'].copy()
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    age_order = ['18岁以下', '18-25岁', '26-35岁', '36-45岁', '46-55岁', '55岁以上']
    
    ax1 = axes[0, 0]
    age_sales = valid_orders.groupby('年龄段')['实际支付金额'].sum().reindex(age_order)
    colors = plt.cm.Blues(np.linspace(0.4, 0.9, len(age_order)))
    bars = ax1.bar(range(len(age_order)), age_sales.values / 1e6, color=colors)
    ax1.set_xticks(range(len(age_order)))
    ax1.set_xticklabels(age_order, rotation=30, ha='right')
    ax1.set_ylabel('销售额 (万元)')
    ax1.set_title('各年龄段消费总额', fontsize=12, fontweight='bold')
    for i, v in enumerate(age_sales.values):
        ax1.text(i, v/1e6 + 50, f'{v/1e6:.0f}万', ha='center', fontsize=9)
    
    ax2 = axes[0, 1]
    member_sales = valid_orders.groupby('会员等级')['实际支付金额'].sum()
    member_order = ['普通', '黄金', '钻石', '黑金']
    member_sales = member_sales.reindex(member_order)
    colors2 = ['#90EE90', '#FFD700', '#C0C0C0', '#2E2E2E']
    bars2 = ax2.bar(range(len(member_order)), member_sales.values / 1e6, color=colors2)
    ax2.set_xticks(range(len(member_order)))
    ax2.set_xticklabels(member_order)
    ax2.set_ylabel('销售额 (万元)')
    ax2.set_title('各会员等级消费总额', fontsize=12, fontweight='bold')
    for i, v in enumerate(member_sales.values):
        ax2.text(i, v/1e6 + 50, f'{v/1e6:.0f}万', ha='center', fontsize=9)
    
    ax3 = axes[1, 0]
    channel_sales = valid_orders.groupby('购买渠道')['实际支付金额'].sum()
    colors3 = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    wedges, texts, autotexts = ax3.pie(channel_sales.values, labels=channel_sales.index, 
                                        autopct='%1.1f%%', colors=colors3, explode=(0.02, 0.02, 0.02))
    ax3.set_title('各购买渠道销售占比', fontsize=12, fontweight='bold')
    
    ax4 = axes[1, 1]
    payment_sales = valid_orders.groupby('支付方式')['实际支付金额'].sum()
    colors4 = ['#2ECC71', '#3498DB', '#9B59B6']
    bars4 = ax4.bar(range(len(payment_sales.index)), payment_sales.values / 1e6, color=colors4)
    ax4.set_xticks(range(len(payment_sales.index)))
    ax4.set_xticklabels(payment_sales.index)
    ax4.set_ylabel('销售额 (万元)')
    ax4.set_title('各支付方式消费总额', fontsize=12, fontweight='bold')
    for i, v in enumerate(payment_sales.values):
        ax4.text(i, v/1e6 + 50, f'{v/1e6:.0f}万', ha='center', fontsize=9)
    
    plt.suptitle('电商平台用户属性与消费分布分析\n（替代桑基图的多维度分布展示）', 
                 fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig('可视化_用户属性分布.png', dpi=150, bbox_inches='tight')
    plt.close()
    
    print("用户属性分布图已保存: 可视化_用户属性分布.png")


def create_cross_analysis_heatmap():
    """创建交叉分析热力图 - 更好地展示多维关系"""
    
    df = pd.read_csv('原始数据_清洗后.csv')
    valid_orders = df[df['订单状态'] == '已完成'].copy()
    
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    pivot1 = valid_orders.pivot_table(
        values='实际支付金额',
        index='购买渠道',
        columns='用户设备类型',
        aggfunc='sum'
    ) / 1e6
    
    im1 = axes[0].imshow(pivot1.values, cmap='YlOrRd', aspect='auto')
    axes[0].set_xticks(range(len(pivot1.columns)))
    axes[0].set_xticklabels(pivot1.columns)
    axes[0].set_yticks(range(len(pivot1.index)))
    axes[0].set_yticklabels(pivot1.index)
    axes[0].set_title('购买渠道 × 设备类型 销售额热力图', fontsize=12, fontweight='bold')
    for i in range(len(pivot1.index)):
        for j in range(len(pivot1.columns)):
            axes[0].text(j, i, f'{pivot1.values[i, j]:.1f}万', ha='center', va='center', fontsize=10)
    plt.colorbar(im1, ax=axes[0], label='销售额(万元)')
    
    member_order = ['普通', '黄金', '钻石', '黑金']
    valid_orders['会员等级'] = pd.Categorical(valid_orders['会员等级'], categories=member_order, ordered=True)
    pivot2 = valid_orders.pivot_table(
        values='实际支付金额',
        index='会员等级',
        columns='支付方式',
        aggfunc='sum'
    ) / 1e6
    
    im2 = axes[1].imshow(pivot2.values, cmap='YlGnBu', aspect='auto')
    axes[1].set_xticks(range(len(pivot2.columns)))
    axes[1].set_xticklabels(pivot2.columns)
    axes[1].set_yticks(range(len(pivot2.index)))
    axes[1].set_yticklabels(pivot2.index)
    axes[1].set_title('会员等级 × 支付方式 销售额热力图', fontsize=12, fontweight='bold')
    for i in range(len(pivot2.index)):
        for j in range(len(pivot2.columns)):
            axes[1].text(j, i, f'{pivot2.values[i, j]:.1f}万', ha='center', va='center', fontsize=10)
    plt.colorbar(im2, ax=axes[1], label='销售额(万元)')
    
    plt.suptitle('多维度交叉分析热力图\n（替代桑基图的更优可视化方案）', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig('可视化_交叉分析热力图.png', dpi=150, bbox_inches='tight')
    plt.close()

    print("交叉分析热力图已保存: 可视化_交叉分析热力图.png")


def create_parallel_coordinates_chart():
    """创建平行坐标图 - 修复Bug 5: 使用平行坐标图展示多维度属性关系"""

    df = pd.read_csv('原始数据_清洗后.csv')
    valid_orders = df[df['订单状态'] == '已完成'].copy()

    age_order = ['18岁以下', '18-25岁', '26-35岁', '36-45岁', '46-55岁', '55岁以上']
    member_order = ['普通', '黄金', '钻石', '黑金']

    category_age_member = valid_orders.groupby(['商品类别', '年龄段', '会员等级'])['实际支付金额'].sum().reset_index()

    fig, axes = plt.subplots(2, 1, figsize=(16, 14))

    ax1 = axes[0]
    pivot_data = category_age_member.pivot_table(
        values='实际支付金额',
        index='商品类别',
        columns='年龄段',
        aggfunc='sum'
    ).fillna(0)
    pivot_data = pivot_data.reindex(columns=age_order)

    x = range(len(age_order))
    colors = plt.cm.tab10(np.linspace(0, 1, len(pivot_data.index)))

    for idx, (category, row) in enumerate(pivot_data.iterrows()):
        ax1.plot(x, row.values / 1e6, marker='o', linewidth=2, label=category, color=colors[idx])

    ax1.set_xticks(x)
    ax1.set_xticklabels(age_order, rotation=30, ha='right')
    ax1.set_ylabel('销售额 (万元)', fontsize=12)
    ax1.set_title('商品类别 × 年龄段 平行坐标图', fontsize=12, fontweight='bold')
    ax1.legend(loc='upper right', fontsize=9)
    ax1.grid(True, alpha=0.3)

    ax2 = axes[1]
    channel_payment = valid_orders.groupby(['购买渠道', '支付方式', '会员等级'])['实际支付金额'].sum().reset_index()
    pivot_data2 = channel_payment.pivot_table(
        values='实际支付金额',
        index='购买渠道',
        columns='会员等级',
        aggfunc='sum'
    ).fillna(0)
    pivot_data2 = pivot_data2.reindex(columns=member_order)

    x2 = range(len(member_order))
    colors2 = ['#FF6B6B', '#4ECDC4', '#45B7D1']

    for idx, (channel, row) in enumerate(pivot_data2.iterrows()):
        ax2.plot(x2, row.values / 1e6, marker='s', linewidth=2.5, label=channel, color=colors2[idx], markersize=8)

    ax2.set_xticks(x2)
    ax2.set_xticklabels(member_order)
    ax2.set_ylabel('销售额 (万元)', fontsize=12)
    ax2.set_title('购买渠道 × 会员等级 平行坐标图', fontsize=12, fontweight='bold')
    ax2.legend(loc='upper left', fontsize=10)
    ax2.grid(True, alpha=0.3)

    plt.suptitle('多维度属性关系平行坐标图\n（桑基图的替代方案：适用于静态属性分类的交叉分布）',
                 fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig('可视化_平行坐标图.png', dpi=150, bbox_inches='tight')
    plt.close()

    print("平行坐标图已保存: 可视化_平行坐标图.png")


def main():
    print("\n" + "=" * 60)
    print("开始生成可视化图表...")
    print("=" * 60)
    
    print("\n[可视化1] 月度销售趋势折线图...")
    create_monthly_trend_chart()
    
    print("\n[可视化2] 用户属性分布图（替代桑基图）...")
    create_age_member_channel_visualization()
    
    print("\n[可视化3] 交叉分析热力图（替代桑基图）...")
    create_cross_analysis_heatmap()

    print("\n[可视化4] 平行坐标图（替代桑基图）...")
    create_parallel_coordinates_chart()

    print("\n" + "=" * 60)
    print("所有可视化图表生成完成！")
    print("=" * 60)


if __name__ == '__main__':
    main()
