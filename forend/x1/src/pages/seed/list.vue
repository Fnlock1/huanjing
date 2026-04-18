<template>
<div>
	<div :style='{"padding":"20px 0","margin":"0px auto","borderColor":"#ddd","borderRadius":"0px","background":"none","borderWidth":"0 0 0px","width":"86%","borderStyle":"solid"}' class="breadcrumb-preview">
		<el-breadcrumb :separator="'>'" :style='{"fontSize":"14px","lineHeight":"1","justifyContent":"flex-start","display":"flex"}'>
			<el-breadcrumb-item class="item1" to="/"><a>首页</a></el-breadcrumb-item>
			<el-breadcrumb-item class="item2" v-for="(item, index) in breadcrumbItem" :key="index"><a>{{item.name}}</a></el-breadcrumb-item>
		</el-breadcrumb>
	</div>
	<div v-if="centerType" :style='{"padding":"20px 0","margin":"0px auto","borderColor":"#ddd","borderRadius":"0px","background":"none","borderWidth":"0 0 0px","width":"86%","borderStyle":"solid"}'>
		<el-button size="mini" @click="backClick">返回</el-button>
	</div>
	<div class="list-preview" :style='{"padding":"0 7%","margin":"0px auto","alignItems":"flex-start","flexWrap":"wrap","background":"#fff","display":"flex","width":"100%","position":"relative","justifyContent":"space-between"}'>
    <el-form :inline="true" :model="formSearch" class="list-form-pv" :style='{"padding":"0px","margin":"20px 0 0","borderColor":"#ddd","alignItems":"center","display":"flex","clear":"both","justifyContent":"center","flexWrap":"wrap","background":"none","borderWidth":"0 0 0px","width":"100%","borderStyle":"solid","height":"auto","order":"1"}'>
      <el-form-item :style='{"margin":"0 5px 0 0"}'>
	    <div class="lable" v-if="true" :style='{"width":"auto","padding":"0 0 0 0px","lineHeight":"42px","textAlign":"right","display":"inline-block"}'>种子名称：</div>
        <el-input v-model="formSearch.zhongzimingcheng" placeholder="种子名称" :style='{"padding":"0px 0px","borderColor":"#ddd","borderRadius":"0px","background":"#fff","borderWidth":"0 0 1px","width":"auto","lineHeight":"36px","borderStyle":"solid","justifyContent":"center","height":"36px","maxWidth":"auto"}'></el-input>
      </el-form-item>
	  <el-button v-if=" true " :style='{"cursor":"pointer","border":"1px solid #ff323250","padding":"0px 8px","margin":"0px 10px 0 10px","color":"#fff","borderRadius":"2px","background":"#0062a5","display":"inline-block","width":"auto","fontSize":"14px","lineHeight":"36px","height":"36px"}' type="primary" @click="getList(1, curFenlei)"><i v-if="true" :style='{"color":"#fff","margin":"0 10px 0 0","fontSize":"14px"}' class="el-icon-search"></i>查询</el-button>
	  <el-button v-if="dataList.length > 0 && btnAuth('seed','新增')" :style='{"cursor":"pointer","border":"0px solid #ccc","padding":"0px 10px","margin":"0px 10px 0 0","color":"#333","borderRadius":"2px","background":"#0062a530","display":"inline-block","width":"auto","fontSize":"14px","lineHeight":"36px","height":"36px"}' type="primary" @click="add('/index/seedAdd')"><i v-if="true" :style='{"color":"#333","margin":"0 10px 0 0","fontSize":"14px"}' class="el-icon-circle-plus-outline"></i>添加</el-button>
    </el-form>
	<div class="list" :style='{"minHeight":"520px","padding":"20px 0 0","margin":"0","background":"none","flex":"1","width":"calc(100% - 0px)","order":"6"}'>
		<!-- 空状态提示 -->
		<div v-if="dataList.length === 0" :style='{"padding":"60px 0","textAlign":"center","color":"#999","fontSize":"14px"}'>
			<p :style='{"fontSize":"16px","margin":"0 0 10px 0"}'>暂无数据</p>
		</div>
		<!-- 数据列表 -->
		<div v-else class="list2 index-pv1" :style='{"padding":"0 0px","flexWrap":"wrap","background":"#fff","display":"flex","width":"100%","justifyContent":"space-between","height":"auto"}'>
			<div :style='{"cursor":"pointer","padding":"0 0 10px","margin":"10px 0 0","borderColor":"#cbcbcb","background":"#fff","borderWidth":"0 0 1px","display":"flex","width":"100%","fontSize":"0","position":"relative","borderStyle":"dotted","height":"auto"}' v-for="(item, index) in dataList" :key="index" @click.stop="toDetail(item)" class="list-item animation-box">
				<div class="item-info" :style='{"padding":"10px","overflow":"hidden","alignItems":"center","color":"#666","flexWrap":"wrap","flex":"1","background":"none","display":"flex","fontSize":"14px","height":"auto"}'>
					<div :style='{"border":"0px solid #eee","padding":"0","margin":"0 20px 0 0","whiteSpace":"nowrap","color":"#666","display":"inline-block","overflow":"hidden","background":"none","width":"auto","lineHeight":"24px","fontSize":"16px","textOverflow":"ellipsis","fontWeight":"600"}' class="name ">{{item.zhongzimingcheng}}</div>
					<div :style='{"border":"0px solid #eee","padding":"0","margin":"0 20px 0 0","whiteSpace":"nowrap","color":"#666","display":"inline-block","overflow":"hidden","background":"none","width":"auto","lineHeight":"24px","fontSize":"16px","textOverflow":"ellipsis","fontWeight":"600"}' class="name ">{{item.zhongzipinzhong}}</div>
					<div :style='{"border":"0px solid #eee","padding":"0","margin":"0 20px 0 0","whiteSpace":"nowrap","color":"#666","display":"inline-block","overflow":"hidden","background":"none","width":"auto","lineHeight":"24px","fontSize":"16px","textOverflow":"ellipsis","fontWeight":"600"}' class="name ">{{item.zuowuleixing}}</div>
					<div :style='{"border":"0px solid #eee","padding":"0","margin":"0 20px 0 0","whiteSpace":"nowrap","color":"#666","display":"inline-block","overflow":"hidden","background":"none","width":"auto","lineHeight":"24px","fontSize":"16px","textOverflow":"ellipsis","fontWeight":"600"}' class="name ">发芽率: {{item.fayoutlv}}%</div>
					<div :style='{"border":"0px solid #eee","padding":"0","margin":"0 20px 0 0","whiteSpace":"nowrap","color":"#666","display":"inline-block","overflow":"hidden","background":"none","width":"auto","lineHeight":"24px","fontSize":"16px","textOverflow":"ellipsis","fontWeight":"600"}' class="name ">产量: {{item.chanliangqianli}}kg</div>
					<div :style='{"padding":"0 10px","display":"inline-block"}'>
					  <span class="icon iconfont icon-shijian21" :style='{"margin":"0 2px 0 0","lineHeight":"1.5","fontSize":"inherit","color":"inherit"}'></span>
					  <span :style='{"color":"inherit","lineHeight":"1.5","fontSize":"inherit"}'>{{item.addtime}}</span>
					</div>
				</div>
			</div>
		</div>
	</div>
	<el-pagination
	  background
	  id="pagination"
	  class="pagination"
	  :pager-count="7"
	  :page-size="pageSize"
	  :page-sizes="pageSizes"
	  prev-text="<"
	  next-text=">"
	  :hide-on-single-page="false"
	  :layout='["total","prev","pager","next","sizes"].join()'
	  :total="total"
	  :style='{"padding":"0","margin":"10px auto","color":"#333","textAlign":"left","width":"100%","lineHeight":"40px","float":"left","fontWeight":"500","height":"40px","order":"50"}'
	  @current-change="curChange"
      @size-change="sizeChange"
	  @prev-click="prevClick"
	  @next-click="nextClick"
	></el-pagination>
  </div>
</div>
</template>

<script>
  export default {
    data() {
      return {
        baseUrl: '',
        breadcrumbItem: [{ name: '种子信息' }],
        formSearch: { zhongzimingcheng: '' },
        dataList: [],
        total: 1,
        pageSize: 12,
		pageSizes: [10,20,30,50],
        totalPage: 1,
        curFenlei: '全部',
        centerType: false,
        sortType: 'id',
        sortOrder: 'desc',
      }
    },
    created() {
		if(this.$route.query.centerType) this.centerType = true
		this.baseUrl = this.$config.baseUrl;
        this.getList(1, '全部');
    },
    methods: {
		add(path) {
			let query = this.centerType ? {centerType: 1} : {}
			this.$router.push({path, query});
		},
        getList(page, fenlei) {
            let params = {page, limit: this.pageSize};
            let searchWhere = {};
            if (this.formSearch.zhongzimingcheng) searchWhere.zhongzimingcheng = '%' + this.formSearch.zhongzimingcheng + '%';
            if (this.sortType) searchWhere.sort = this.sortType
            if (this.sortOrder) searchWhere.order = this.sortOrder
            
            console.log('请求种子数据:', `seed/${this.centerType?'page':'list'}`, Object.assign(params, searchWhere));
            
            this.$http.get(`seed/${this.centerType?'page':'list'}`, {params: Object.assign(params, searchWhere)}).then(res => {
                console.log('种子数据响应:', res);
                if (res.code == 0) {
                    this.dataList = res.data.list || [];
                    this.total = Number(res.data.total);
                    this.pageSize = Number(res.data.pageSize);
                    this.totalPage = res.data.totalPage;
                    this.pageSizes = [this.pageSize, this.pageSize*2, this.pageSize*3, this.pageSize*5];
                    console.log('种子数据渲染:', this.dataList.length, '条');
                } else {
                    console.error('种子数据获取失败:', res.msg);
                }
            }).catch(err => {
                console.error('种子数据请求错误:', err);
            });
        },
        curChange(page) { this.getList(page); },
        prevClick(page) { this.getList(page); },
        sizeChange(size) { this.pageSize = size; this.getList(1); },
        nextClick(page) { this.getList(page); },
        toDetail(item) {
            let params = { id: item.id }
            if(this.centerType) params.centerType = 1
            this.$router.push({path: '/index/seedDetail', query: params});
        },
        btnAuth(tableName,key) {
            return this.centerType ? this.isBackAuth(tableName,key) : this.isAuth(tableName,key)
        },
        backClick() { this.$router.push({path: '/index/center'}); },
    }
  }
</script>

<style rel="stylesheet/scss" lang="scss" scoped>
	.list-preview .list-form-pv .el-input { width: auto; }
	.breadcrumb-preview .el-breadcrumb :deep() .el-breadcrumb__separator { margin: 0 9px; color: #ccc; font-weight: 500; }
	.breadcrumb-preview .el-breadcrumb .item1 :deep() .el-breadcrumb__inner a { color: #333; display: inline-block; }
	.breadcrumb-preview .el-breadcrumb .item2 :deep() .el-breadcrumb__inner a { color: #666; display: inline-block; }
	.list-form-pv .el-input :deep() .el-input__inner { border-radius: 0px; padding: 0 10px; color: #333; background: #fff; width: 160px; font-size: 14px; border-color: #ddd; border-width: 0 0 1px; line-height: 36px; border-style: solid; height: 36px; }
	.list .index-pv1 .animation-box { transform: rotate(0deg) scale(1); z-index: initial; }
	.list .index-pv1 .animation-box:hover { transform: rotate(0deg) scale(1); transition: 0.3s; z-index: 1; }
	#pagination.el-pagination :deep() .el-pager .number { cursor: pointer; padding: 0 4px; margin: 0 5px; color: #666; background: #f4f4f5; border-radius: 2px; font-size: 13px; line-height: 28px; min-width: 30px; height: 28px; }
	#pagination.el-pagination :deep() .el-pager .number:hover { color: #fff; background: #0062a5; }
	#pagination.el-pagination :deep() .el-pager .number.active { color: #FFF; background: #0062a5; }
</style>
