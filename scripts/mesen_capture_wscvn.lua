local output_path = os.getenv("WSCVN_SCREENSHOT") or "mesen-wscvn.png"
local capture_frame = tonumber(os.getenv("WSCVN_CAPTURE_FRAME") or "120")
local press_duration = tonumber(os.getenv("WSCVN_PRESS_DURATION") or "2")
local frame_count = 0
local a_press_frames = {}

for frame_text in string.gmatch(os.getenv("WSCVN_PRESS_A_FRAMES") or "", "[^,]+") do
  local start_frame = tonumber(frame_text)
  if start_frame ~= nil then
    for offset = 0, press_duration - 1 do
      a_press_frames[start_frame + offset] = true
    end
  end
end

local function apply_input()
  emu.setInput({ a = a_press_frames[frame_count] == true }, 0)
end

local function capture_framebuffer()
  frame_count = frame_count + 1
  if frame_count < capture_frame then
    return
  end

  local png = emu.takeScreenshot()
  local output = assert(io.open(output_path, "wb"))
  output:write(png)
  output:close()
  emu.stop(0)
end

emu.addEventCallback(apply_input, emu.eventType.inputPolled)
emu.addEventCallback(capture_framebuffer, emu.eventType.endFrame)
