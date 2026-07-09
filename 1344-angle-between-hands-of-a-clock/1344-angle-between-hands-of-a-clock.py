class Solution:
    def angleClock(self, hour: int, minutes: int) -> float:
        m_angle = (360 * (minutes / 60)) % 360
        h_angle = (30 * hour + m_angle / 12) % 360
        ans = abs(h_angle - m_angle)
        return min(ans, 360 - ans)