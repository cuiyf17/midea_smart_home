from custom_components.midea_smart_home.device_mapping._common import *

# Cloud V2 (Thing Model) mapping for Midea 0xDB front-load washers.
# Verified against MDH12F10 (product_model 38138392 / subtype 13924).
# Program table (59 entries) generated from the official device spec
#   https://wmspecs.oss-cn-hangzhou.aliyuncs.com/midea_json_new/DB/0000.db.13924.json

DEVICE_MAPPING = {
    "default": {
        "rationale": ["off", "on"],
        "entities": {
            Platform.SELECT: {
                "program": {
                    "thing_key": "frontLoadWasher.currentWashingProgramId",
                    "options": [0, 1, 2, 3, 7, 8, 9, 10, 15, 19, 23, 29, 45, 47, 63, 103, 106, 132, 163, 223, 240, 70, 72, 73, 75, 84, 86, 90, 91, 92, 95, 224, 234, 281, 284, 166, 167, 168, 169, 172, 174, 175, 181, 182, 188, 216, 219, 229, 282, 178, 187, 194, 195, 267, 268, 269, 271, 277, 283],
                    "options_translation_keys": ["洗涤 · 棉麻", "洗涤 · 节能", "洗涤 · 快速", "洗涤 · 混合", "洗涤 · 筒自洁", "洗涤 · 运动服", "洗涤 · 单脱水", "洗涤 · 漂+脱", "洗涤 · 羽绒服", "洗涤 · 童装", "洗涤 · 精华30'", "洗涤 · 浸泡洗", "洗涤 · 冷水洗", "洗涤 · 除菌螨", "洗涤 · 毛巾/浴巾", "洗涤 · 羊毛", "洗涤 · 热护精洗", "洗涤 · 超净渍", "洗涤 · 深度筒清洁", "洗涤 · 大件", "洗涤 · 除毛", "洗烘 · 混合", "洗烘 · 超净渍", "洗烘 · 羊毛", "洗烘 · 羽绒服", "洗烘 · 棉麻", "洗烘 · 童装", "洗烘 · 运动服", "洗烘 · 快速", "洗烘 · 5kg洗烘", "洗烘 · 毛巾/浴巾", "洗烘 · 大件", "洗烘 · 除菌螨", "洗烘 · 除毛", "洗烘 · 热护精洗", "烘干 · 混合", "烘干 · 3kg烘干", "烘干 · 羊毛", "烘干 · 羽绒服", "烘干 · 童装", "烘干 · 除菌螨", "烘干 · 定时烘", "烘干 · 棉麻", "烘干 · 运动服", "烘干 · 小件烘", "烘干 · 毛巾/浴巾", "烘干 · 快速", "烘干 · 大件", "烘干 · 除毛", "护理 · 羽绒服", "护理 · 晒被子", "护理 · 婴儿服", "护理 · 羊毛", "护理 · 大件", "护理 · 棉麻", "护理 · 运动服", "护理 · 空气洗", "护理 · 混合", "护理 · 除毛"],
                },
                "temperature": {
                    "thing_key": "frontLoadWasher.temperatureLevel",
                    "options": [1, 2, 3, 4, 5, 6],
                    "options_translation_keys": ["冷水", "20°C", "30°C", "40°C", "60°C", "95°C"],
                },
                "dehydration_speed": {
                    "thing_key": "frontLoadWasher.dehydrationSpeed",
                    "options": [0, 1, 2, 3, 4, 5, 6],
                    "options_translation_keys": ["免脱水", "400转", "600转", "800转", "1000转", "1200转", "1400转"],
                },
                "water_level": {
                    "thing_key": "frontLoadWasher.waterLevel",
                    "options": [5, 1, 2, 3, 4],
                    "options_translation_keys": ["自动", "L1", "L2", "L3", "L4"],
                },
                "rinse_count": {
                    "thing_key": "frontLoadWasher.rinseCount",
                    "options": [1, 2, 3, 4],
                    "options_translation_keys": ["1次", "2次", "3次", "4次"],
                },
                "dry_level": {
                    "thing_key": "frontLoadWasher.dryLevel",
                    "options": [0, 1, 2, 3],
                    "options_translation_keys": ["关闭", "低", "中", "高"],
                },
            },
            Platform.SWITCH: {
                "power": {
                    "thing_key": "frontLoadWasher.power",
                    "device_class": SwitchDeviceClass.SWITCH,
                },
                "night_wash": {"thing_key": "frontLoadWasher.nightWashSwitch"},
                "cycle_memory": {"thing_key": "frontLoadWasher.programMemorySwitch"},
                "fresh_air": {"thing_key": "frontLoadWasher.freshDeodorizationSwitch"},
                "steam_wash": {"thing_key": "frontLoadWasher.steamWashSwitch"},
                "prewash": {"thing_key": "frontLoadWasher.prewashSwitch"},
            },
            Platform.LOCK: {
                "lock": {"thing_key": "childLock.childLockSwitch"},
            },
            Platform.BUTTON: {
                "start": {
                    "module_code": "frontLoadWasher",
                    "action_code": "startPluginWashing",
                    "body": {},
                },
                "pause": {
                    "module_code": "frontLoadWasher",
                    "action_code": "pauseWashing",
                    "body": {},
                },
            },
            Platform.SENSOR: {
                "running_status": {
                    "thing_key": "frontLoadWasher.workStatus",
                    "device_class": SensorDeviceClass.ENUM,
                },
                "work_mode": {"thing_key": "frontLoadWasher.workMode"},
                "remain_time": {
                    "thing_key": "frontLoadWasher.remainingRunningTime",
                    "unit_of_measurement": "min",
                    "state_class": SensorStateClass.MEASUREMENT,
                },
                "error_code": {"thing_key": "frontLoadWasher.errorCode"},
                "mcu_version": {"thing_key": "frontLoadWasher.mcuFunctionVersion"},
                "wash_time_value": {
                    "thing_key": "frontLoadWasher.washTime",
                    "unit_of_measurement": "min",
                },
                "dehydration_time_value": {
                    "thing_key": "frontLoadWasher.dehydrationTime",
                    "unit_of_measurement": "min",
                },
            },
            Platform.BINARY_SENSOR: {
                "door_opened": {
                    "thing_key": "frontLoadWasher.doorState",
                    "value_on": [1, 3],
                },
                "detergent_lack": {"thing_key": "frontLoadWasher.detergentLackStatus"},
                "softener_lack": {"thing_key": "frontLoadWasher.softenerLackStatus"},
                "remote_control": {"thing_key": "frontLoadWasher.remoteControlSwitch"},
                "bucket_water_overheating": {
                    "thing_key": "frontLoadWasher.bucketWaterOverheatingStatus"
                },
            },
        }
    }
}
