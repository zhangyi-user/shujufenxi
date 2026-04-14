import pandas as pd
import ecommerce_analysis

print("=" * 60)
print("运行主程序并验证修复结果")
print("=" * 60)

df, results = ecommerce_analysis.main()

print("\n" + "="*60)
print("Bug 1 验证: 退货/取消订单金额是否为0")
print("="*60)
print("源数据中各状态订单金额:")
print(df.groupby('订单状态')['实际支付金额'].sum().round(2))
print()
print("退货/取消订单中非0金额的记录数:")
invalid_orders = df[df['订单状态'].isin(['已取消', '已退货'])]
nonzero_count = (invalid_orders['实际支付金额'] != 0).sum()
print(f"  非0金额的记录数: {nonzero_count}")

print("\n" + "="*60)
print("Bug 2 验证: 周度汇总排除已取消/已退货订单")
print("="*60)
weekly_df = results['weekly'][0]
print(f"周度汇总总销售额: {weekly_df['周度销售额'].sum().round(2):,.2f}")
print(f"已完成订单总金额: {df[df['订单状态'] == '已完成']['实际支付金额'].sum().round(2):,.2f}")
print(f"所有订单总金额: {df['实际支付金额'].sum().round(2):,.2f}")

print("\n" + "="*60)
print("所有验证完成!")
print("="*60)
