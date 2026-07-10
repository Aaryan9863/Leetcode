class SnapshotArray:

    def __init__(self, length: int):
        self.arr = [0] * length
        self.current_snap_id = 0
        self.snaparr = []
        self.current_changes = {} 
    def set(self, index: int, val: int) -> None:
        if index < len(self.arr):
            self.arr[index] = val
            self.current_changes[index] = val 
    def snap(self) -> int:
        self.snaparr.append(self.current_changes.copy()) 
        self.current_changes.clear() 
        self.current_snap_id += 1
        return self.current_snap_id - 1
    def get(self, index: int, snap_id: int) -> int:
        for id in range(snap_id, -1, -1):
            if index in self.snaparr[id]:
                return self.snaparr[id][index]
        return 0
# Your SnapshotArray object will be instantiated and called as such:
# obj = SnapshotArray(length)
# obj.set(index,val)
# param_2 = obj.snap()
# param_3 = obj.get(index,snap_id)