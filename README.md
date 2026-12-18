![视频图片重复对比 / Video & Image Duplicate Check](cover.png)

# 视频图片重复对比
# Video & Image Duplicate Check

这是一个用来查重的 skill。给它一条帖子链接、一张图片或一段视频，它会先用文案关键词找到其他人发布的图片或视频，再对比画面本身，判断是不是同一条内容。

This skill checks whether a video or image repeats content that other people have already posted. Give it a post link, an image, or a video. It first uses caption keywords to find other people's images or videos, then compares the pictures themselves.

关键词只用来找候选。文案像，不代表画面重复；题材相同，也不代表是同一条。

Keywords only find candidates. Similar captions do not mean the pictures are the same, and the same topic does not mean it is the same clip.

## 能查什么 / What it can check

- 一条 X 帖子里的视频或图片 / A video or image in an X post
- 单独发来的图片或视频 / An image or video sent on its own
- 如果给的是回复，会先找到带媒体的原帖 / If the link is a reply, it first finds the original post that has the media

## 怎么判断 / How it decides

它先用文案里的独特说法去搜。原句搜不到别人的帖子时，改用画面里的人名、事件和动作。找到候选后下载媒体，视频按时间抽帧，再和原内容逐帧对比。

It first searches distinctive phrases from the caption. If that wording does not find anyone else's post, it searches names, events, and actions visible in the picture. It downloads the candidate media, extracts video frames over time, and compares them with the original.

| 结果 / Result | 画面上是什么样 / What the pictures show |
| --- | --- |
| 同一条 / Same clip | 构图、动作顺序和时长基本一致，可能多了水印、压缩或轻微裁边 / Framing, action order, and length mostly match. A watermark, compression, or a slight crop may differ. |
| 同一段素材的另一版 / Another cut of the same footage | 同一时刻的人物、动作和背景一致，但裁得更近、更远，或长短不同 / The same moment shows the same people, action, and background, but the crop is tighter or wider, or the length differs. |
| 同一事件的另一版 / Another version of the same event | 拍的是同一现场，但景别、前景或剪辑明显不同，不能算同一条 / It is the same scene, but the shot size, foreground, or edit is clearly different. This is not the same clip. |
| 不重复 / Not a duplicate | 人物或现场对不上 / The people or the scene do not match. |

对比脚本在 `scripts/compare_frames.py`。它给出的分数只作提示，最后仍要看同一时刻的并排画面。

The comparison script is `scripts/compare_frames.py`. Its scores are only a hint. The final call still comes from looking at side-by-side frames from the same moment.

## 结果里有什么 / What the result includes

- 这条有没有和其他人发布的内容重复 / Whether this item repeats something other people posted
- 重复或相近的帖子链接、作者和发布时间 / Links, authors, and post times of matching or similar posts
- 画面差别：水印、裁切、时长、景别 / Picture differences: watermark, crop, length, and shot size
- 这次搜索覆盖到哪里。没搜到不等于没有 / How far this search reached. Not finding a copy does not prove none exists.

它只做对比，不会发帖、删帖或改动任何内容。

It only compares. It does not post, delete, or change anything.

## 怎么用 / How to use

把这个仓库里的 `SKILL.md` 和 `scripts/compare_frames.py` 装进支持 skill 的助手，然后把要查的帖子链接、图片或视频发给它，说一句「查一下这条有没有和别人重复」。

Install `SKILL.md` and `scripts/compare_frames.py` from this repository into an assistant that supports skills. Then send the post link, image, or video and ask it to check whether the item repeats someone else's post.

脚本需要 Python 3、Pillow、NumPy，以及用来抽帧的 ffmpeg。

The script needs Python 3, Pillow, NumPy, and ffmpeg for frame extraction.
