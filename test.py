from job_server import search_job_info

def run_test(keyword, title):
    """封装一个测试函数，打印更清晰"""
    print(f"\n{'=' * 50}")
    print(f"🔍 正在搜索: {title}")
    print(f"{'=' * 50}")
    result = search_job_info(keyword)
    print(result)

# 1. 热门技术岗
run_test("Python工程师 薪资待遇 2026", "Python工程师 薪资待遇")

# 2. AI新兴岗位
run_test("AI训练师 职业前景", "AI训练师 职业前景")

# 3. 前端开发行情
run_test("前端开发 转行 出路 2026", "前端开发 行业现状")

# 4. 应届生薪资
run_test("Java后端开发 应届生 起薪", "Java后端 应届生薪资")

# 5. 冷门高薪岗
run_test("量化研究员 门槛 待遇", "量化研究员 门槛与待遇")

# 6. 非技术岗
run_test("互联网产品经理 35岁 职业发展", "产品经理 职业瓶颈")

# 7. 地域差异对比
run_test("深圳 跨境电商运营 平均工资", "深圳 跨境电商运营薪资")