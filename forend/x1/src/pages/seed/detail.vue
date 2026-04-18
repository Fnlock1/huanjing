<template>
<div>
	<div :style='{"padding":"20px 0","margin":"0px auto","borderColor":"#ddd","borderRadius":"0px","background":"none","borderWidth":"0 0 0px","width":"86%","borderStyle":"solid"}' class="breadcrumb-preview">
		<el-breadcrumb :separator="'>'" :style='{"fontSize":"14px","lineHeight":"1","justifyContent":"flex-start","display":"flex"}'>
			<el-breadcrumb-item class="item1" to="/"><a>首页</a></el-breadcrumb-item>
			<el-breadcrumb-item class="item2" v-for="(item, index) in breadcrumbItem" :key="index" to="/index/seedList"><a>{{item.name}}</a></el-breadcrumb-item>
			<el-breadcrumb-item class="item3"><a href="javascript:void(0);">详情</a></el-breadcrumb-item>
		</el-breadcrumb>
	</div>
	<div :style='{"padding":"20px 0","margin":"0px auto","borderColor":"#ddd","borderRadius":"0px","background":"none","borderWidth":"0 0 0px","width":"86%","borderStyle":"solid"}'>
		<el-button size="mini" @click="backClick">返回</el-button>
	</div>
	<div class="detail-preview" :style='{"padding":"20px 7%","margin":"0 auto","alignItems":"flex-start","flexWrap":"wrap","background":"#fff","display":"flex","width":"100%","position":"relative","justifyContent":"space-between"}'>
		<div class="attr" :style='{"padding":"0","margin":"0","flexWrap":"wrap","background":"none","flex":"1","display":"flex","width":"100%","position":"relative","justifyContent":"space-between"}'>
			<div class="info" :style='{"minHeight":"460px","padding":"0","margin":"0","borderRadius":"0px","flexWrap":"wrap","background":"#dff4ff","display":"flex","width":"100%","justifyContent":"space-between"}'>
				<div class="item" :style='{"padding":"0","margin":"0 0 10px 0","borderColor":"#eccc19","alignItems":"center","display":"flex","justifyContent":"center","overflow":"hidden","borderRadius":"0px","background":"#6bc1fa","borderWidth":"0 0 0px","width":"100%","lineHeight":"auto","position":"relative","borderStyle":"solid","height":"40px"}'>
					<div :style='{"width":"auto","padding":"0","fontSize":"16px","lineHeight":"32px","color":"#fff","display":"block"}'>{{detail.zhongzimingcheng}}</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>种子名称</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.zhongzimingcheng}}</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>种子品种</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.zhongzipinzhong}}</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>作物类型</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.zuowuleixing}}</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>品牌</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.pinpai}}</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>产地</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.chandi}}</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>发芽率</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.fayoutlv}}%</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>生长周期</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.shengzhouqi}}天</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>产量潜力</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.chanliangqianli}}kg</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>播种季节</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.bozhongjijie}}</div>
				</div>
				<div class="item" :style='{"padding":"0 20px","margin":"0 0 4px 0","borderColor":"#28890b10","background":"none","borderWidth":"0px","display":"flex","width":"48%","borderStyle":"solid","justifyContent":"space-between"}'>
					<div class="lable" :style='{"padding":"0 10px","color":"#333","borderRadius":"20px","textAlign":"center","background":"#fff","width":"auto","fontSize":"13px","lineHeight":"24px","minWidth":"80px","fontWeight":"500","height":"24px"}'>描述</div>
					<div :style='{"padding":"0px 10px 0","fontSize":"14px","lineHeight":"24px","color":"#333","flex":"1","height":"auto"}'>{{detail.miaoshu}}</div>
				</div>
				<div class="btn" :style='{"width":"100%","padding":"0 20px","flexWrap":"wrap","display":"flex"}'>
					<el-button :style='{"border":"0px solid #009cf530","cursor":"pointer","padding":"0 10px","margin":"0 5px 0 0","outline":"none","color":"#fff","borderRadius":"2px","background":"#009cf5","width":"auto","lineHeight":"36px","fontSize":"14px","height":"36px"}' v-if="btnAuth('seed','修改')" @click="editClick">修改</el-button>
					<el-button :style='{"border":"0px solid #f5340030","cursor":"pointer","padding":"0 10px","margin":"0 5px 0 0","outline":"none","color":"#fff","borderRadius":"2px","background":"#f53400","width":"auto","lineHeight":"36px","fontSize":"14px","height":"36px"}' v-if="btnAuth('seed','删除')" @click="delClick">删除</el-button>
				</div>
			</div>
		</div>
	</div>
</div>
</template>

<script>
  export default {
    data() {
      return {
        tablename: 'seed',
        baseUrl: '',
        breadcrumbItem: [{ name: '种子信息' }],
        title: '',
        id: 0,
        detail: {},
        centerType: false,
      }
    },
    created() {
		if(this.$route.query.centerType) this.centerType = true
        this.init();
    },
    methods: {
        init() {
		  this.id = this.$route.query.id
          this.baseUrl = this.$config.baseUrl;
          
          console.log('请求种子详情:', this.tablename + '/detail/' + this.id);
          
          this.$http.get(this.tablename + '/detail/'  + this.id, {}).then(res => {
            console.log('种子详情响应:', res);
            
            if (res.code == 0) {
              this.detail = res.data || {};
			  this.title = this.detail.zhongzimingcheng;
			  this.$forceUpdate();
              console.log('种子详情渲染:', this.detail);
            } else {
              console.error('种子详情获取失败:', res.msg);
              this.$message.error('获取详情失败' + res.msg);
            }
          }).catch(err => {
            console.error('种子详情请求错误:', err);
            this.$message.error('网络请求失败');
          });
        },
		backClick(){ history.back() },
		btnAuth(tableName,key){ return this.centerType ? this.isBackAuth(tableName,key) : this.isAuth(tableName,key) },
		editClick(){ this.$router.push(`/index/seedAdd?type=edit&&id=${this.detail.id}`); },
		async delClick(){
			await this.$confirm('是否删除此种子信息？').then(_ => {
			    this.$http.post('seed/delete', [this.detail.id]).then(res => {
					if (res.code == 0) {
						this.$message({ type: 'success', message: '删除成功!', duration: 1500, onClose: () => history.back() });
					} else {
						this.$message.error('删除失败' + res.msg);
					}
			    });
			  }).catch(_ => {});
		},
    }
  }
</script>

<style scoped>
.breadcrumb-preview .el-breadcrumb ::v-deep .el-breadcrumb__separator {
  margin: 0 9px;
  color: #ccc;
  font-weight: 500;
}
.breadcrumb-preview .el-breadcrumb .item1 ::v-deep .el-breadcrumb__inner a {
  color: #333;
  display: inline-block;
}
.breadcrumb-preview .el-breadcrumb .item2 ::v-deep .el-breadcrumb__inner a {
  color: #666;
  display: inline-block;
}
.breadcrumb-preview .el-breadcrumb .item3 ::v-deep .el-breadcrumb__inner a {
  color: #999;
  display: inline-block;
}
</style>
