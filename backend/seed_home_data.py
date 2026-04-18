# coding:utf-8
"""
首页数据种子脚本 - 生成首页展示所需的测试数据
包括：新闻公告、气候数据、土壤信息、种子信息
"""
import os
import sys
import django
import random
from datetime import datetime, timedelta

# 设置Django环境
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# 设置基准时间为2025年12月1日（2026年1月之前）
BASE_TIME = datetime(2025, 12, 1, 0, 0, 0)

from api.models import Soil, Seed, qihoushuju, news, newstype, yonghu

# 新闻标题库
NEWS_TITLES = [
    '2024年春季农业生产指导意见发布',
    '全国粮食产量连续5年稳定在1.3万亿斤以上',
    '农业农村部：加强春耕备耕工作',
    '新型农业技术推广培训通知',
    '关于做好当前农业生产管理工作的通知',
    '粮食作物病虫害防控技术方案',
    '农业气象灾害预警及应对措施',
    '高标准农田建设推进情况通报',
    '农业绿色发展行动计划实施方案',
    '农作物良种推广补贴政策说明',
    '土壤保护与质量提升工作指南',
    '智慧农业技术应用示范项目启动',
    '农业保险投保理赔工作通知',
    '农产品质量安全监管要求',
    '农业合作社规范化建设指导',
    '农村土地流转政策最新解读',
    '农业机械化发展推进方案',
    '节水灌溉技术推广应用通知',
    '有机肥料使用技术指导',
    '农药减量增效行动方案',
]

# 新闻图片URL库（使用占位图服务）
NEWS_PICTURES = [
    'https://picsum.photos/seed/agri1/300/300.jpg',
    'https://picsum.photos/seed/agri2/300/300.jpg',
    'https://picsum.photos/seed/agri3/300/300.jpg',
    'https://picsum.photos/seed/agri4/300/300.jpg',
    'https://picsum.photos/seed/agri5/300/300.jpg',
    'https://picsum.photos/seed/agri6/300/300.jpg',
    'https://picsum.photos/seed/agri7/300/300.jpg',
    'https://picsum.photos/seed/agri8/300/300.jpg',
    'https://picsum.photos/seed/agri9/300/300.jpg',
    'https://picsum.photos/seed/agri10/300/300.jpg',
    'https://picsum.photos/seed/farm1/300/300.jpg',
    'https://picsum.photos/seed/farm2/300/300.jpg',
    'https://picsum.photos/seed/farm3/300/300.jpg',
    'https://picsum.photos/seed/crop1/300/300.jpg',
    'https://picsum.photos/seed/crop2/300/300.jpg',
    'https://picsum.photos/seed/harvest1/300/300.jpg',
    'https://picsum.photos/seed/harvest2/300/300.jpg',
    'https://picsum.photos/seed/soil1/300/300.jpg',
    'https://picsum.photos/seed/seed1/300/300.jpg',
]
# 新闻内容模板
NEWS_CONTENTS = [
    '为深入贯彻落实中央农村工作会议精神，进一步做好当前农业生产工作，现就有关事项通知如下：一、加强组织领导，落实工作责任。各级农业部门要高度重视农业生产工作，切实加强组织领导，明确工作责任。二、强化技术指导，提高生产水平。要组织农技人员深入田间地头，开展技术指导和培训。三、加强监督检查，确保工作落实。要建立健全监督检查机制，确保各项措施落到实处。',
    '近日，农业农村部发布最新数据显示，我国粮食产量连续5年稳定在1.3万亿斤以上，粮食安全根基更加稳固。这一成就的取得，得益于党中央、国务院的坚强领导，以及广大农民群众和农业科技工作者的辛勤付出。下一步，将继续实施藏粮于地、藏粮于技战略，加强高标准农田建设，推进农业科技创新，确保粮食产能稳定提升。',
    '当前正值春耕备耕的关键时期，各地农业部门要积极行动起来，扎实做好各项准备工作。一是做好农资储备和供应，确保种子、化肥、农药等农资充足供应。二是加强农机具检修和调试，确保春耕期间农机具正常运行。三是开展技术培训和技术指导，提高农民科学种植水平。四是加强气象监测预警，及时发布天气信息，指导农民合理安排农事活动。',
    '为提高农业生产科技含量，促进农业增效、农民增收，决定开展新型农业技术推广培训活动。培训内容包括：智慧农业技术、精准施肥技术、病虫害绿色防控技术、节水灌溉技术等。培训对象为各乡镇农业技术人员、种粮大户、家庭农场主等。培训时间为期3个月，采取理论教学与实地操作相结合的方式。',
    '根据气象部门预测，今年春季气候总体有利于农业生产，但部分地区可能出现干旱、倒春寒等不利天气。为此，各地要做好以下工作：一是密切关注天气变化，及时发布预警信息。二是制定应急预案，做好抗旱、防冻物资储备。三是加强田间管理，适时浇水施肥，促进作物健康生长。四是加强病虫害监测预报，及时开展统防统治。',
]


class HomeDataGenerator:
    """首页数据生成器"""
    
    @staticmethod
    def create_news_types():
        """创建新闻分类"""
        print("\n📂 开始创建新闻分类...")
        
        type_names = ['农业政策', '技术指南', '气象预警', '市场动态', '培训通知']
        created_types = []
        
        for type_name in type_names:
            news_type, created = newstype.objects.get_or_create(
                typename=type_name,
                defaults={
                    'id': int(BASE_TIME.timestamp() * 1000) + random.randint(1, 10000),
                }
            )
            created_types.append(news_type)
            if created:
                print(f"  ✓ 创建分类: {type_name}")
            else:
                print(f"  - 分类已存在: {type_name}")
        
        print(f"✅ 新闻分类创建完成！共 {len(created_types)} 个")
        return created_types
    
    @staticmethod
    def generate_news_data(count=20):
        """生成新闻公告数据"""
        print(f"\n📰 开始生成 {count} 条新闻公告数据...")
        
        # 获取所有分类
        news_types = list(newstype.objects.all())
        if not news_types:
            news_types = HomeDataGenerator.create_news_types()
        
        # 获取或创建管理员用户
        admin_user, _ = yonghu.objects.get_or_create(
            yonghuzhanghao='admin',
            defaults={
                'id': 1,
                'xingming': '系统管理员',
                'mima': 'admin123',
                'xingbie': '男',
            }
        )
        
        news_list = []
        for i in range(count):
            # 随机选择标题和内容
            title = NEWS_TITLES[i % len(NEWS_TITLES)]
            if i >= len(NEWS_TITLES):
                title = f'{title}（{i+1}）'
            
            content = random.choice(NEWS_CONTENTS)
            
            # 生成添加时间（最近30天内）
            days_ago = random.randint(0, 30)
            hours_ago = random.randint(0, 23)
            add_time = BASE_TIME - timedelta(days=days_ago, hours=hours_ago)
            
            # 随机选择图片
            picture = random.choice(NEWS_PICTURES)
            
            news_item = news(
                id=int(BASE_TIME.timestamp() * 1000) + i + 30000000,
                title=title,
                introduction=content[:100] + '...',
                typename=random.choice(news_types).typename,
                name=admin_user.xingming,
                headportrait='',
                clicknum=random.randint(0, 500),
                thumbsupnum=random.randint(0, 100),
                crazilynum=random.randint(0, 20),
                storeupnum=random.randint(0, 50),
                picture=picture,
                content=f'<p>{content}</p><p>发布时间：{add_time.strftime("%Y-%m-%d %H:%M")}</p>',
            )
            news_item.addtime = add_time
            news_list.append(news_item)
            
            # 批量插入
            if len(news_list) >= 10:
                news.objects.bulk_create(news_list)
                print(f"  已插入 {min(i+1, count)}/{count} 条新闻数据")
                news_list = []
        
        if news_list:
            news.objects.bulk_create(news_list)
        
        print(f"✅ 新闻公告数据生成完成！共 {count} 条")
    
    @staticmethod
    def generate_climate_data(count=50):
        """生成近期气候数据（用于首页展示）"""
        print(f"\n🌤 开始生成 {count} 条近期气候数据...")
        
        climate_list = []
        start_date = BASE_TIME - timedelta(days=10)
        
        FENGXIANG_OPTIONS = ['北风', '南风', '东风', '西风', '东北风', '东南风', '西南风', '西北风']
        TESHUTIANQI_OPTIONS = ['', '', '', '雾霾', '霜冻', '', '', '']
        ZHONGYAOTIANQI_OPTIONS = ['', '', '', '高温预警', '', '', '']
        ZONGYUNLIANG_OPTIONS = ['晴天', '少云', '多云', '阴天', '小雨', '', '', '']
        NENGJIANDU_OPTIONS = ['优(>10km)', '良(5-10km)', '中(2-5km)', '']
        
        for i in range(count):
            shijian = start_date + timedelta(hours=i*4)
            yuefen = shijian.month
            
            # 根据月份生成气候数据
            if yuefen in [12, 1, 2]:
                dimian_wendu = random.uniform(-5, 10)
                ludian_wendu = random.uniform(-10, 5)
            elif yuefen in [3, 4, 5]:
                dimian_wendu = random.uniform(10, 25)
                ludian_wendu = random.uniform(5, 15)
            elif yuefen in [6, 7, 8]:
                dimian_wendu = random.uniform(25, 38)
                ludian_wendu = random.uniform(20, 28)
            else:
                dimian_wendu = random.uniform(10, 22)
                ludian_wendu = random.uniform(5, 15)
            
            climate = qihoushuju(
                id=int(BASE_TIME.timestamp() * 1000) + i + 40000000,
                dangdishijian=shijian,
                dimianwendu=round(dimian_wendu, 2),
                qixiangzhandaqiya=round(random.uniform(990, 1040), 2),
                haipingmiandaqiya=round(random.uniform(1000, 1050), 2),
                xiangduishidu=round(random.uniform(40, 90), 2),
                fengxiang=random.choice(FENGXIANG_OPTIONS),
                teshutianqi=random.choice(TESHUTIANQI_OPTIONS),
                pingjunfengsu=round(random.uniform(0, 10), 2),
                zhongyaotianqi=random.choice(ZHONGYAOTIANQI_OPTIONS),
                zongyunliang=random.choice(ZONGYUNLIANG_OPTIONS),
                nengjiandu=random.choice(NENGJIANDU_OPTIONS),
                ludianwendu=round(ludian_wendu, 2)
            )
            climate_list.append(climate)
            
            if len(climate_list) >= 20:
                qihoushuju.objects.bulk_create(climate_list)
                print(f"  已插入 {min(i+1, count)}/{count} 条气候数据")
                climate_list = []
        
        if climate_list:
            qihoushuju.objects.bulk_create(climate_list)
        
        print(f"✅ 近期气候数据生成完成！共 {count} 条")
    
    @staticmethod
    def generate_soil_data(count=30):
        """生成土壤信息数据（用于首页展示）"""
        print(f"\n🌱 开始生成 {count} 条土壤信息数据...")
        
        soil_list = []
        locations = [
            '黑龙江省哈尔滨市', '吉林省长春市', '辽宁省沈阳市',
            '河南省郑州市', '山东省济南市', '河北省石家庄市',
            '江苏省南京市', '安徽省合肥市', '湖北省武汉市',
        ]
        
        TURANGLEIXING_OPTIONS = ['黑土', '红壤', '黄壤', '褐土', '潮土', '水稻土']
        TUDIRAYLEIXING_OPTIONS = ['耕地', '林地', '草地', '园地']
        TURANGFEILI_OPTIONS = ['高', '中高', '中', '中低']
        TURANGZHIDI_OPTIONS = ['壤土', '砂土', '粘土', '砂壤土']
        PAISHUIXING_OPTIONS = ['良好', '较好', '一般']
        BAOSHUINENGLI_OPTIONS = ['强', '较强', '中']
        
        for i in range(count):
            feili_dengji = random.choice(TURANGFEILI_OPTIONS)
            
            if feili_dengji == '高':
                youjizhi = random.uniform(30, 50)
                dan_hanliang = random.uniform(2.0, 4.0)
                lin_hanliang = random.uniform(20, 40)
                jia_hanliang = random.uniform(150, 250)
                pH_zhi = random.uniform(6.0, 7.5)
            elif feili_dengji == '中高':
                youjizhi = random.uniform(20, 35)
                dan_hanliang = random.uniform(1.5, 3.0)
                lin_hanliang = random.uniform(15, 30)
                jia_hanliang = random.uniform(120, 200)
                pH_zhi = random.uniform(5.5, 8.0)
            else:
                youjizhi = random.uniform(10, 25)
                dan_hanliang = random.uniform(0.8, 2.0)
                lin_hanliang = random.uniform(8, 20)
                jia_hanliang = random.uniform(60, 150)
                pH_zhi = random.uniform(5.0, 8.5)
            
            soil = Soil(
                id=int(BASE_TIME.timestamp() * 1000) + i + 50000000,
                tudimingcheng=f'{random.choice(TURANGLEIXING_OPTIONS)}-{random.randint(1, 999):03d}号样点',
                tudirayleixing=random.choice(TUDIRAYLEIXING_OPTIONS),
                turangfeili=feili_dengji,
                turangzhidi=random.choice(TURANGZHIDI_OPTIONS),
                turangleixing=random.choice(TURANGLEIXING_OPTIONS),
                turangphzhi=round(pH_zhi, 2),
                youjizhihanliang=round(youjizhi, 2),
                danlinjiahanliang=f'N:{dan_hanliang:.2f}/P:{lin_hanliang:.2f}/K:{jia_hanliang:.2f}',
                danhanliang=round(dan_hanliang, 2),
                linhanliang=round(lin_hanliang, 2),
                jiahanliang=round(jia_hanliang, 2),
                yanjiandu=round(random.uniform(0.1, 3.0), 2),
                zhongjinshuhanliang=round(random.uniform(0.01, 1.0), 3),
                turangshidu=round(random.uniform(20, 40), 2),
                turangwendu=round(random.uniform(10, 25), 2),
                turangshendu=round(random.uniform(30, 80), 2),
                paishuixing=random.choice(PAISHUIXING_OPTIONS),
                baoshuinengli=random.choice(BAOSHUINENGLI_OPTIONS),
                weizhi=random.choice(locations),
                beizhu=f'首页展示数据 #{i+1}'
            )
            soil_list.append(soil)
            
            if len(soil_list) >= 10:
                Soil.objects.bulk_create(soil_list)
                print(f"  已插入 {min(i+1, count)}/{count} 条土壤数据")
                soil_list = []
        
        if soil_list:
            Soil.objects.bulk_create(soil_list)
        
        print(f"✅ 土壤信息数据生成完成！共 {count} 条")
    
    @staticmethod
    def generate_seed_data(count=30):
        """生成种子信息数据（用于首页展示）"""
        print(f"\n🌾 开始生成 {count} 条种子信息数据...")
        
        seed_list = []
        
        ZUOWULEIXING_OPTIONS = ['粮食作物', '蔬菜', '水果', '油料作物']
        ZHONGZIPINZHONG_OPTIONS = {
            '粮食作物': ['水稻', '小麦', '玉米', '大豆'],
            '蔬菜': ['番茄', '黄瓜', '白菜', '辣椒'],
            '水果': ['苹果', '梨', '桃', '葡萄'],
            '油料作物': ['花生', '油菜', '芝麻'],
        }
        PINZHONG_NAMES = ['优质品种', '高产系列', '抗病虫害型', '耐旱型', '改良品种']
        CHANDI_OPTIONS = ['黑龙江', '吉林', '河南', '山东', '河北', '江苏', '安徽', '湖北']
        KANGBINGXING_OPTIONS = ['强', '较强', '中等']
        CHENGSHUQI_OPTIONS = ['早熟', '中熟', '晚熟']
        BOZHONGJIJIE_OPTIONS = ['春季', '夏季', '秋季']
        RENZHENGXINXI_OPTIONS = ['有机认证', '绿色食品', '无公害农产品', '常规种子']
        
        for i in range(count):
            zuowu_leixing = random.choice(ZUOWULEIXING_OPTIONS)
            pinzhong_list = ZHONGZIPINZHONG_OPTIONS[zuowu_leixing]
            juti_pinzhong = random.choice(pinzhong_list)
            
            if zuowu_leixing == '粮食作物':
                chanliang = random.uniform(400, 700)
                shengzhou = random.randint(100, 160)
                fayv_lv = random.uniform(88, 96)
            elif zuowu_leixing == '蔬菜':
                chanliang = random.uniform(2000, 4000)
                shengzhou = random.randint(50, 100)
                fayv_lv = random.uniform(85, 94)
            else:
                chanliang = random.uniform(300, 2000)
                shengzhou = random.randint(80, 200)
                fayv_lv = random.uniform(80, 92)
            
            seed = Seed(
                id=int(BASE_TIME.timestamp() * 1000) + i + 60000000,
                zhongzimingcheng=f'{juti_pinzhong}{random.choice(PINZHONG_NAMES)}',
                zhongzipinzhong=f'{juti_pinzhong}-{random.randint(100, 999)}',
                zuowuleixing=zuowu_leixing,
                pinpai=f'品牌{random.randint(1, 30):02d}',
                chandi=random.choice(CHANDI_OPTIONS),
                fayoutlv=round(fayv_lv, 2),
                shengzhouqi=shengzhou,
                shiyiwendufanwei=f'{random.randint(12, 18)}-{random.randint(25, 32)}℃',
                kangbingxing=random.choice(KANGBINGXING_OPTIONS),
                kanghanxing=random.choice(KANGBINGXING_OPTIONS),
                kanghandu=round(random.uniform(2, 5), 1),
                chanliangqianli=round(chanliang, 2),
                chengshuqi=random.choice(CHENGSHUQI_OPTIONS),
                bozhongjijie=random.choice(BOZHONGJIJIE_OPTIONS),
                zhongzidaxiao=random.choice(['大', '中', '小']),
                zhongziyanse=random.choice(['黄色', '白色', '红色', '褐色']),
                zhongzichundu=round(random.uniform(92, 99), 1),
                baozhiqi=random.choice([12, 18, 24]),
                renzhengxinxi=random.choice(RENZHENGXINXI_OPTIONS),
                tupian='',
                miaoshu=f'{juti_pinzhong}优质种子，{random.choice(PINZHONG_NAMES)}，适合大规模种植。首页展示数据 #{i+1}'
            )
            seed_list.append(seed)
            
            if len(seed_list) >= 10:
                Seed.objects.bulk_create(seed_list)
                print(f"  已插入 {min(i+1, count)}/{count} 条种子数据")
                seed_list = []
        
        if seed_list:
            Seed.objects.bulk_create(seed_list)
        
        print(f"✅ 种子信息数据生成完成！共 {count} 条")


def main():
    """主函数"""
    print("="*60)
    print("🏠 粮食产量预测系统 - 首页数据生成器")
    print("="*60)
    
    # 显示当前数据统计
    print("\n📊 当前数据统计:")
    print(f"  - 新闻分类: {newstype.objects.count()} 个")
    print(f"  - 新闻公告: {news.objects.count()} 条")
    print(f"  - 土壤信息: {Soil.objects.count()} 条")
    print(f"  - 种子信息: {Seed.objects.count()} 条")
    print(f"  - 气候数据: {qihoushuju.objects.count()} 条")
    
    # 询问是否清空现有数据
    print("\n" + "="*60)
    choice = input("是否清空现有首页数据？(y/n，默认n): ").strip().lower()
    if choice == 'y':
        print("\n🗑 正在清空现有数据...")
        news.objects.all().delete()
        newstype.objects.all().delete()
        print("✅ 首页数据已清空")
    
    # 生成数据
    print("\n" + "="*60)
    print("开始生成首页数据...")
    print("="*60)
    
    # 1. 创建新闻分类
    HomeDataGenerator.create_news_types()
    
    # 2. 生成新闻公告（20条）
    HomeDataGenerator.generate_news_data(20)
    
    # 3. 生成近期气候数据（50条）
    HomeDataGenerator.generate_climate_data(50)
    
    # 4. 生成土壤信息（30条）
    HomeDataGenerator.generate_soil_data(30)
    
    # 5. 生成种子信息（30条）
    HomeDataGenerator.generate_seed_data(30)
    
    # 最终统计
    print("\n" + "="*60)
    print("📈 首页数据生成完成！最终统计:")
    print("="*60)
    print(f"  ✅ 新闻分类: {newstype.objects.count()} 个")
    print(f"  ✅ 新闻公告: {news.objects.count()} 条")
    print(f"  ✅ 土壤信息: {Soil.objects.count()} 条")
    print(f"  ✅ 种子信息: {Seed.objects.count()} 条")
    print(f"  ✅ 气候数据: {qihoushuju.objects.count()} 条")
    print("="*60)
    print("\n🎉 首页数据生成完成！访问首页即可查看数据。")
    print("   首页地址: http://localhost:8082/index/home")


if __name__ == '__main__':
    main()
