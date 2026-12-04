"""标讯大数据 MCP 服务离线兼容性与新工具测试。"""

import asyncio
import importlib.util
import os
import unittest
from pathlib import Path
from unittest.mock import patch


SERVER_PATH = Path(__file__).resolve().parents[1] / "server" / "mcp_server.py"
SPEC = importlib.util.spec_from_file_location("bidding_mcp_server_test", SERVER_PATH)
assert SPEC and SPEC.loader
server = importlib.util.module_from_spec(SPEC)
with patch.dict(os.environ, {"INTEGRATOR_ID": "test-id", "SECRET_ID": "test-sid", "SECRET_KEY": "test-skey"}), patch("dotenv.load_dotenv"):
    SPEC.loader.exec_module(server)


class BiddingContractTests(unittest.TestCase):
    def test_all_legacy_and_new_tools_registered(self) -> None:
        tools = {t.name for t in asyncio.run(server.mcp.list_tools())}
        legacy = {
            "bid_bigdata_bid_win_stats",
            "bid_bigdata_bidding_info",
            "bid_bigdata_tender_stats",
            "bid_bigdata_procurement_stats",
            "bid_bigdata_fuzzy_search",
            "bid_bigdata_bid_search",
            "bid_bigdata_planned_projects",
        }
        added = {
            "bid_bigdata_potential_opportunities",
            "bid_bigdata_purchase_search",
            "bid_bigdata_bidding_detail",
            "bid_bigdata_purchase_detail",
        }
        self.assertTrue(legacy.issubset(tools))
        self.assertEqual(tools, legacy | added)

    def test_new_opportunity_and_detail_tools_forward_product_ids(self) -> None:
        with patch.object(server, "call_api", return_value={"total": 1, "resultList": []}) as api:
            server.bid_bigdata_potential_opportunities(matchKeyword="视觉检测", biddingInterval="3个月内")
        api.assert_called_once_with(
            "66d5b7e1537c3f61d646c4d8",
            {"matchKeyword": "视觉检测", "biddingInterval": "3个月内", "pageIndex": 1, "pageSize": 50},
        )

        with patch.object(server, "call_api", return_value={"total": 1, "resultList": []}) as api:
            server.bid_bigdata_purchase_search(matchKeyword="传感器")
        api.assert_called_once_with(
            "66d5b7e1537c3f61d646c588",
            {"matchKeyword": "传感器", "pageIndex": 1, "pageSize": 50},
        )

        with patch.object(server, "call_api", return_value={"biddingId": "b-1"}) as api:
            server.bid_bigdata_bidding_detail("b-1")
        api.assert_called_once_with("66bf124bf134a4c21b4fc367", {"matchKeyword": "b-1"})

        with patch.object(server, "call_api", return_value={"purchaseId": "p-1"}) as api:
            server.bid_bigdata_purchase_detail("p-1")
        api.assert_called_once_with("66d5b7e1537c3f61d646c59a", {"matchKeyword": "p-1"})


if __name__ == "__main__":
    unittest.main()
