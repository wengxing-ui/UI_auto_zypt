import pytest
from handles.home_handle import HomeHandle

class TestHomePage:
    def test_full_business_flow(self, logged_in_home_handle: HomeHandle):
        """完整业务流程测试 - 基于录制脚本"""
        
        logged_in_home_handle.expand_tree_node("下游：口腔器械销售及服务", "svg")
        logged_in_home_handle.expand_tree_node("延伸服务", "path")
        logged_in_home_handle.select_tree_leaf("口腔整形")
        logged_in_home_handle.verify_content("856")
        
        logged_in_home_handle.reset_search()
        logged_in_home_handle.verify_content("7716")
        
        
        logged_in_home_handle.search_enterprise("四川")
        logged_in_home_handle.verify_table_content("四川乐达华鑫药用玻璃制品有限公司")
        
        detail_page = logged_in_home_handle.open_enterprise_detail("四川巧盒物联科技有限公司")
        logged_in_home_handle.verify_enterprise_view(detail_page)
        logged_in_home_handle.close_detail_page(detail_page)
        
        logged_in_home_handle.navigate_pagination("right")
        logged_in_home_handle.navigate_pagination("right")
        logged_in_home_handle.navigate_pagination("left")
        logged_in_home_handle.verify_table_content("四川翠宏食品有限公司")
        
        logged_in_home_handle.navigate_to_page("10")
        logged_in_home_handle.verify_table_content("四川雅齐医疗科技有限公司")
        
        logged_in_home_handle.logout()
