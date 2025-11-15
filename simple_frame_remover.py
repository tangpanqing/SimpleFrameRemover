import torch

class SimpleFrameRemover:
    # 输入参数：只需要视频和要删除的帧数
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "video": ("VIDEO", {"description": "输入的视频"}),
                "frames_to_remove": ("INT", {"default": 12, "min": 1, "description": "要删除的帧数"}),
                "target_fps": ("INT", {"default": 30, "min": 1, "description": "目标帧率"}),
            }
        }

    # 输出：处理后的视频
    RETURN_TYPES = ("VIDEO",)
    RETURN_NAMES = ("output_video",)
    FUNCTION = "remove_frames"
    CATEGORY = "视频处理"

    def remove_frames(self, video, frames_to_remove, target_fps):
        # 拿到原始帧列表
        original_frames = video["frames"].copy()
        total_original = len(original_frames)

        # 检查：不能删太多（至少留1帧）
        if frames_to_remove >= total_original:
            raise ValueError("删除的帧数不能比原始帧还多！")

        # 要保留的帧数 = 原始帧数 - 要删除的帧数
        total_keep = total_original - frames_to_remove

        # 简单逻辑：均匀删除（每隔几帧删1帧，避免扎堆）
        keep_frames = []
        for i in range(total_keep):
            # 计算该保留原始帧的哪个位置
            original_index = int(i * total_original / total_keep)
            keep_frames.append(original_frames[original_index])

        # 打包成新视频（其他信息都不变，只换帧和帧率）
        new_video = {
            "frames": keep_frames,
            "fps": target_fps,
            "width": video.get("width"),
            "height": video.get("height"),
            "audio": video.get("audio"),  # 音频不动
            "audio_sample_rate": video.get("audio_sample_rate")
        }

        return (new_video,)

# 注册节点
NODE_CLASS_MAPPINGS = {
    "SimpleFrameRemover": SimpleFrameRemover
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "SimpleFrameRemover": "SimpleFrameRemover(Tang)"
}
