# coding:utf-8
"""
数据种子脚本 - 生成大量随机测试数据
包含土壤信息、种子信息、气候数据，并使用XGBoost生成预测产量
"""
import os
import sys
import django
import random
from datetime import datetime, timedelta
import numpy as np

# 设置Django环境
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# 设置基准时间为2025年12月1日（2026年1月之前）
BASE_TIME = datetime(2025, 12, 1, 0, 0, 0)

from api.models import Soil, Seed, qihoushuju

# 尝试导入XGBoost，如果未安装则使用简单算法
try:
    import xgboost as xgb
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    HAS_XGBOOST = True
    print("✓ 已检测到 XGBoost，将使用机器学习模型预测产量")
except ImportError:
    HAS_XGBOOST = False
    print("⚠ 未安装 XGBoost，将使用简化算法生成数据")
    print("  安装命令: pip install xgboost scikit-learn")


class DataGenerator:
    """数据生成器"""
    
    # 15个玉米品种品牌及其10°C低温发芽率（按发芽率降序排列）
    SEED_BRANDS = [
        {'name': '德美亚1号', 'fayu': 85, 'weight': 300},  # 最大
        {'name': '德美亚2号', 'fayu': 83, 'weight': 280},
        {'name': '垦沃7901', 'fayu': 82, 'weight': 260},
        {'name': '德美亚3号', 'fayu': 81, 'weight': 240},
        {'name': 'CS5101', 'fayu': 80, 'weight': 220},
        {'name': '克玉66', 'fayu': 79, 'weight': 200},
        {'name': '东农257', 'fayu': 78, 'weight': 190},
        {'name': '东农270', 'fayu': 77, 'weight': 180},
        {'name': '绥玉99', 'fayu': 76, 'weight': 170},
        {'name': '龙单170', 'fayu': 75, 'weight': 160},
        {'name': '益农玉18', 'fayu': 74, 'weight': 150},
        {'name': '吉单56', 'fayu': 73, 'weight': 140},
        {'name': '东单1331', 'fayu': 71, 'weight': 130},
        {'name': '先玉1781', 'fayu': 70, 'weight': 120},
        {'name': '垦玉10号', 'fayu': 69, 'weight': 110},  # 最小
    ]
    
    # 土壤类型分布（东北三省）
    SOIL_TYPES = [
        {'type': '壤土', 'percentage': 70},
        {'type': '沙质壤土', 'percentage': 20},
        {'type': '粘壤土', 'percentage': 5},
        {'type': '粘土', 'percentage': 1},
        {'type': '沙土', 'percentage': 3},
    ]
    
    # 东北三省地区
    NORTHEAST_LOCATIONS = [
        '黑龙江省哈尔滨市', '黑龙江省齐齐哈尔市', '黑龙江省牡丹江市',
        '黑龙江省佳木斯市', '黑龙江省大庆市', '黑龙江省绥化市',
        '黑龙江省黑河市', '黑龙江省鸡西市', '黑龙江省双鸭山市',
        '吉林省长春市', '吉林省吉林市', '吉林省四平市',
        '吉林省通化市', '吉林省白城市', '吉林省松原市',
        '吉林省辽源市', '吉林省延边州',
        '辽宁省沈阳市', '辽宁省铁岭市', '辽宁省抚顺市',
        '辽宁省阜新市', '辽宁省本溪市', '辽宁省辽阳市',
        '辽宁省鞍山市', '辽宁省营口市', '辽宁省丹东市',
    ]
    
    # 气候相关数据选项
    FENGXIANG_OPTIONS = ['北风', '南风', '东风', '西风', '东北风', '东南风', '西南风', '西北风', '无风']
    TESHUTIANQI_OPTIONS = ['', '', '', '', '', '', '', '雾霾', '霜冻', '冰雹']  # 90%正常
    ZHONGYAOTIANQI_OPTIONS = ['', '', '', '', '', '', '', '高温预警', '低温预警', '大风预警']  # 90%正常
    ZONGYUNLIANG_OPTIONS = ['晴天', '晴天', '晴天', '少云', '少云', '多云', '多云', '阴天', '小雨', '小雪']
    
    @staticmethod
    def get_soil_type_by_distribution():
        """根据分布比例随机选择土壤类型"""
        rand = random.randint(1, 100)
        cumulative = 0
        for soil_info in DataGenerator.SOIL_TYPES:
            cumulative += soil_info['percentage']
            if rand <= cumulative:
                return soil_info['type']
        return '壤土'  # 默认
    
    @staticmethod
    def generate_soil_data(count=3000):
        """生成土壤信息数据"""
        print(f"\n🌱 开始生成 {count} 条土壤信息数据...")
        
        soil_list = []
        
        for i in range(count):
            # 根据分布选择土壤类型
            turang_zhidi = DataGenerator.get_soil_type_by_distribution()
            
            # 根据土壤类型生成相关属性
            if turang_zhidi == '壤土':
                feili_dengji = random.choice(['高', '中高', '中高', '中', '中'])
                shidu = random.uniform(20, 35)
                pH_zhi = random.uniform(6.0, 7.5)
            elif turang_zhidi == '沙质壤土':
                feili_dengji = random.choice(['中', '中', '中低'])
                shidu = random.uniform(15, 28)
                pH_zhi = random.uniform(5.5, 7.0)
            elif turang_zhidi == '粘壤土':
                feili_dengji = random.choice(['中高', '中', '中'])
                shidu = random.uniform(25, 40)
                pH_zhi = random.uniform(6.5, 8.0)
            elif turang_zhidi == '粘土':
                feili_dengji = random.choice(['中', '中低'])
                shidu = random.uniform(30, 45)
                pH_zhi = random.uniform(6.0, 7.5)
            else:  # 沙土
                feili_dengji = random.choice(['中低', '低'])
                shidu = random.uniform(12, 22)
                pH_zhi = random.uniform(5.0, 6.5)
            
            # 根据肥力等级生成相关的化学性质
            if feili_dengji == '高':
                youjizhi = random.uniform(30, 50)
                dan_hanliang = random.uniform(2.0, 4.0)
                lin_hanliang = random.uniform(20, 40)
                jia_hanliang = random.uniform(150, 250)
            elif feili_dengji == '中高':
                youjizhi = random.uniform(20, 35)
                dan_hanliang = random.uniform(1.5, 3.0)
                lin_hanliang = random.uniform(15, 30)
                jia_hanliang = random.uniform(120, 200)
            elif feili_dengji == '中':
                youjizhi = random.uniform(15, 25)
                dan_hanliang = random.uniform(1.0, 2.0)
                lin_hanliang = random.uniform(10, 20)
                jia_hanliang = random.uniform(80, 150)
            elif feili_dengji == '中低':
                youjizhi = random.uniform(8, 15)
                dan_hanliang = random.uniform(0.5, 1.5)
                lin_hanliang = random.uniform(5, 15)
                jia_hanliang = random.uniform(50, 100)
            else:  # 低
                youjizhi = random.uniform(3, 10)
                dan_hanliang = random.uniform(0.2, 1.0)
                lin_hanliang = random.uniform(2, 8)
                jia_hanliang = random.uniform(20, 60)
            
            # 物理性质
            wendu = random.uniform(5, 20)  # 东北地区温度较低
            shendu = random.uniform(20, 100)
            yanjiandu = random.uniform(0.1, 3.0)
            zhongjinshu = random.uniform(0.01, 1.5)
            
            soil = Soil(
                id=int(BASE_TIME.timestamp() * 1000) + i,
                tudimingcheng=f'{turang_zhidi}-{random.randint(1, 999):03d}号样点',
                tudirayleixing='耕地',
                turangfeili=feili_dengji,
                turangzhidi=turang_zhidi,
                turangleixing='黑土',
                turangphzhi=round(pH_zhi, 2),
                youjizhihanliang=round(youjizhi, 2),
                danlinjiahanliang=f'N:{dan_hanliang:.2f}/P:{lin_hanliang:.2f}/K:{jia_hanliang:.2f}',
                danhanliang=round(dan_hanliang, 2),
                linhanliang=round(lin_hanliang, 2),
                jiahanliang=round(jia_hanliang, 2),
                yanjiandu=round(yanjiandu, 2),
                zhongjinshuhanliang=round(zhongjinshu, 3),
                turangshidu=round(shidu, 2),
                turangwendu=round(wendu, 2),
                turangshendu=round(shendu, 2),
                paishuixing=random.choice(['良好', '良好', '较好', '较好', '一般']),
                baoshuinengli=random.choice(['强', '较强', '较强', '中']),
                weizhi=random.choice(DataGenerator.NORTHEAST_LOCATIONS),
                beizhu=f'东北地区{turang_zhidi}土壤样本 #{i+1}'
            )
            soil_list.append(soil)
            
            # 批量插入，每100条提交一次
            if len(soil_list) >= 100:
                Soil.objects.bulk_create(soil_list)
                print(f"  已插入 {i+1}/{count} 条土壤数据")
                soil_list = []
        
        # 插入剩余数据
        if soil_list:
            Soil.objects.bulk_create(soil_list)
        
        print(f"✅ 土壤信息数据生成完成！共 {count} 条")
    
    @staticmethod
    def generate_seed_data(count=3000):
        """生成种子信息数据"""
        print(f"\n🌾 开始生成 {count} 条种子信息数据...")
        
        seed_list = []
        
        # 根据权重生成品牌选择列表（权重越大，出现次数越多）
        weighted_brands = []
        for brand in DataGenerator.SEED_BRANDS:
            # 每个品牌根据weight重复添加，保证德美亚1号出现最多
            weighted_brands.extend([brand] * brand['weight'])
        
        for i in range(count):
            # 从加权列表中随机选择，保证分布符合权重
            brand_info = random.choice(weighted_brands)
            brand_name = brand_info['name']
            base_fayu = brand_info['fayu']
            
            # 在品牌基准发芽率附近波动
            fayv_lv = base_fayu + random.uniform(-3, 3)
            fayv_lv = max(60, min(95, fayv_lv))  # 限制在60-95之间
            
            # 玉米相关参数
            chanliang = random.uniform(500, 900)  # 亩产500-900公斤
            shengzhou = random.randint(110, 140)  # 生育期110-140天
            
            seed = Seed(
                id=int(BASE_TIME.timestamp() * 1000) + i + 10000000,
                zhongzimingcheng=f'{brand_name}玉米种子',
                zhongzipinzhong=f'玉米-{brand_name}',
                zuowuleixing='粮食作物',
                pinpai=brand_name,
                chandi=random.choice(DataGenerator.NORTHEAST_LOCATIONS),
                fayoutlv=round(fayv_lv, 2),
                shengzhouqi=shengzhou,
                shiyiwendufanwei=f'{random.randint(8, 12)}-{random.randint(25, 32)}℃',
                kangbingxing=random.choice(['强', '较强', '较强', '中等']),
                kanghanxing=random.choice(['较强', '较强', '中等', '中等']),
                kanghandu=round(random.uniform(2.0, 4.5), 1),
                chanliangqianli=round(chanliang, 2),
                chengshuqi=random.choice(['中熟', '中晚熟', '晚熟']),
                bozhongjijie='春季',
                zhongzidaxiao=random.choice(['中', '中大', '大']),
                zhongziyanse='黄色',
                zhongzichundu=round(random.uniform(95, 99.5), 1),
                baozhiqi=random.choice([12, 18, 24]),
                renzhengxinxi=random.choice(['有机认证', '绿色食品', '地理标志产品', '常规种子']),
                tupian='',
                miaoshu=f'{brand_name}玉米种子，10°C低温发芽率{base_fayu}%，适合东北地区种植。#{i+1}'
            )
            seed_list.append(seed)
            
            # 批量插入
            if len(seed_list) >= 100:
                Seed.objects.bulk_create(seed_list)
                print(f"  已插入 {i+1}/{count} 条种子数据")
                seed_list = []
        
        if seed_list:
            Seed.objects.bulk_create(seed_list)
        
        print(f"✅ 种子信息数据生成完成！共 {count} 条")
    
    @staticmethod
    def generate_climate_data(count=5000):
        """生成气候数据 - 东北地区，地面温度10°C左右"""
        print(f"\n🌤 开始生成 {count} 条气候数据...")
        
        climate_list = []
        start_date = datetime(2023, 4, 1)  # 从春季开始
        
        for i in range(count):
            # 生成连续的时间序列（春季到秋季，4月-10月）
            shijian = start_date + timedelta(hours=i*6)  # 每6小时一条记录
            
            # 根据月份生成合理的气候数据
            yuefen = shijian.month
            
            # 东北地区季节性温度变化，地面温度主要在10°C左右
            if yuefen in [4, 5]:  # 春季
                dimian_wendu = random.uniform(5, 15)
                ludian_wendu = random.uniform(2, 10)
            elif yuefen in [6, 7, 8]:  # 夏季
                dimian_wendu = random.uniform(15, 25)
                ludian_wendu = random.uniform(12, 20)
            elif yuefen in [9, 10]:  # 秋季
                dimian_wendu = random.uniform(5, 15)
                ludian_wendu = random.uniform(0, 10)
            else:  # 其他月份（不应该出现）
                dimian_wendu = random.uniform(8, 12)
                ludian_wendu = random.uniform(5, 8)
            
            qixiang_dayaqi = random.uniform(990, 1030)
            haiping_dayaqi = qixiang_dayaqi + random.uniform(0, 20)
            xiangdui_shidu = random.uniform(40, 85)
            pingjun_fengsu = random.uniform(1, 8)
            
            climate = qihoushuju(
                id=int(BASE_TIME.timestamp() * 1000) + i + 20000000,
                dangdishijian=shijian,
                dimianwendu=round(dimian_wendu, 2),
                qixiangzhandaqiya=round(qixiang_dayaqi, 2),
                haipingmiandaqiya=round(haiping_dayaqi, 2),
                xiangduishidu=round(xiangdui_shidu, 2),
                fengxiang=random.choice(DataGenerator.FENGXIANG_OPTIONS),
                teshutianqi=random.choice(DataGenerator.TESHUTIANQI_OPTIONS),
                pingjunfengsu=round(pingjun_fengsu, 2),
                zhongyaotianqi=random.choice(DataGenerator.ZHONGYAOTIANQI_OPTIONS),
                zongyunliang=random.choice(DataGenerator.ZONGYUNLIANG_OPTIONS),
                nengjiandu='优(>10km)',
                ludianwendu=round(ludian_wendu, 2)
            )
            climate_list.append(climate)
            
            # 批量插入
            if len(climate_list) >= 200:
                qihoushuju.objects.bulk_create(climate_list)
                print(f"  已插入 {i+1}/{count} 条气候数据")
                climate_list = []
        
        if climate_list:
            qihoushuju.objects.bulk_create(climate_list)
        
        print(f"✅ 气候数据生成完成！共 {count} 条")


def train_xgboost_and_predict():
    """使用XGBoost训练模型并预测产量"""
    if not HAS_XGBOOST:
        print("\n⚠ 跳过XGBoost预测（未安装XGBoost库）")
        return
    
    print("\n🤖 开始使用XGBoost进行产量预测...")
    
    try:
        # 获取土壤数据用于训练
        soils = Soil.objects.all().values(
            'turangphzhi', 'youjizhihanliang', 'danhanliang',
            'linhanliang', 'jiahanliang', 'turangshidu',
            'turangwendu', 'yanjiandu'
        )
        
        if len(soils) < 100:
            print("⚠ 数据量不足，跳过XGBoost训练")
            return
        
        # 准备训练数据
        X = []
        for soil in soils:
            features = [
                soil['turangphzhi'] or 6.5,
                soil['youjizhihanliang'] or 20,
                soil['danhanliang'] or 1.5,
                soil['linhanliang'] or 15,
                soil['jiahanliang'] or 120,
                soil['turangshidu'] or 25,
                soil['turangwendu'] or 15,
                soil['yanjiandu'] or 1.0
            ]
            X.append(features)
        
        X = np.array(X)
        
        # 生成模拟的产量标签（基于特征的加权组合 + 随机噪声）
        y = (
            X[:, 0] * 50 +  # pH值
            X[:, 1] * 10 +  # 有机质
            X[:, 2] * 100 +  # 氮含量
            X[:, 3] * 5 +  # 磷含量
            X[:, 4] * 2 +  # 钾含量
            X[:, 5] * 3 +  # 湿度
            X[:, 6] * 8 +  # 温度
            X[:, 7] * -20 +  # 盐碱度（负相关）
            np.random.normal(0, 50, len(X))  # 随机噪声
        )
        
        # 分割训练集和测试集
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # 训练XGBoost模型
        model = xgb.XGBRegressor(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.1,
            random_state=42
        )
        
        print("  正在训练XGBoost模型...")
        model.fit(X_train, y_train)
        
        # 评估模型
        train_score = model.score(X_train, y_train)
        test_score = model.score(X_test, y_test)
        print(f"  ✓ 模型训练完成！")
        print(f"  - 训练集 R² 得分: {train_score:.4f}")
        print(f"  - 测试集 R² 得分: {test_score:.4f}")
        
        # 使用模型预测所有土壤的产量
        print("  正在预测所有土壤的产量...")
        all_predictions = model.predict(X)
        
        # 将预测结果添加到土壤数据的备注中
        soils_all = list(Soil.objects.all())
        update_count = 0
        
        for i, soil in enumerate(soils_all):
            predicted_yield = max(0, all_predictions[i])  # 确保产量非负
            soil.beizhu = f'{soil.beizhu} | XGBoost预测产量: {predicted_yield:.2f} kg/亩'
            
            if i % 500 == 0:
                print(f"  更新预测结果 {i+1}/{len(soils_all)}")
            update_count += 1
        
        # 批量更新
        Soil.objects.bulk_update(soils_all, ['beizhu'], batch_size=200)
        print(f"  ✅ 已更新 {update_count} 条土壤数据的产量预测结果")
        
    except Exception as e:
        print(f"  ❌ XGBoost预测出错: {str(e)}")
        import traceback
        traceback.print_exc()


def main():
    """主函数"""
    print("="*60)
    print("🌾 粮食产量预测系统 - 数据种子生成器")
    print("="*60)
    
    # 询问用户是否清空现有数据
    print("\n📋 当前数据统计:")
    print(f"  - 土壤信息: {Soil.objects.count()} 条")
    print(f"  - 种子信息: {Seed.objects.count()} 条")
    print(f"  - 气候数据: {qihoushuju.objects.count()} 条")
    
    choice = input("\n是否清空现有数据？(y/n，默认n): ").strip().lower()
    if choice == 'y':
        print("\n🗑 正在清空现有数据...")
        Soil.objects.all().delete()
        Seed.objects.all().delete()
        qihoushuju.objects.all().delete()
        print("✅ 数据已清空")
    
    # 生成数据
    print("\n" + "="*60)
    print("开始生成测试数据...")
    print("="*60)
    
    # 生成土壤信息（3000条）
    DataGenerator.generate_soil_data(3000)
    
    # 生成种子信息（3000条）
    DataGenerator.generate_seed_data(3000)
    
    # 生成气候数据（5000条）
    DataGenerator.generate_climate_data(5000)
    
    # 使用XGBoost进行产量预测
    train_xgboost_and_predict()
    
    # 最终统计
    print("\n" + "="*60)
    print("📊 数据生成完成！最终统计:")
    print("="*60)
    print(f"  ✅ 土壤信息: {Soil.objects.count()} 条")
    print(f"  ✅ 种子信息: {Seed.objects.count()} 条")
    print(f"  ✅ 气候数据: {qihoushuju.objects.count()} 条")
    print("="*60)
    print("\n🎉 所有数据生成完成！可以开始测试系统了。")


if __name__ == '__main__':
    main()
