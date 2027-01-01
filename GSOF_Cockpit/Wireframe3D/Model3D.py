## Created on: 31 Dec 2026
## Author    : Guy Soffer

import os, math
from GSOF_Cockpit.Gauge_base import Gauge
from GSOF_Cockpit.GraphicsLib import imageLoad, drawLine, fillSurface

from GSOF_3dWireFrame.Lib3D import Object_WireFrame as OWF
from GSOF_3dWireFrame.Lib3D import Object_base as OB
from GSOF_3dWireFrame.Lib3D import Objects
from GSOF_3dWireFrame.Lib3D import WireFrame_display as DISP
from GSOF_3dWireFrame.GAL_base import Gal_base
PI = math.pi

class Gal_mock(Gal_base):
    def __init__(self, screen, resX, resY, color=Gal_base.WHITE):
        super().__init__(resX, resY, color)
        self.screen = screen

    def clearScreen(self, color=None) -> None:
        fillSurface(self.screen, super().clearScreen(color))

    def drawLine(self, color, p1, p2):
        drawLine(self.screen, color, p1, p2)

    def refreshdisplay(self, fps=0, cls=True):
        return #super().refreshdisplay(fps, cls)

    def wait(self):
        return

    def quit(self):
        return

class Model3D(Gauge):
    def __init__(self, screen, pos=(0, 0), size=(0, 0), bodyImage=None, world=None,
                 scale=500, minViewDistance=50, maxViewDistance=5000):
        path = os.path.dirname(__file__)
        if bodyImage == None:
            bodyImage = imageLoad(os.path.join(path, "../skin/Frame_Rect.png"))

        super().__init__(screen, bodyImage, pos, size)

        if world == None:
            net = (
                OWF.Object_wireFrame(obj=Objects.net(25, 25), color=(0, 100, 0))
                .rotate(x=PI / 2, y=0, z=0)
                .translate(-1000, -1000, -1000)
                .scale(0.2).setOrigin()
            )
            axis = (
                OWF.Object_wireFrame(
                    filename=os.path.join(path, "../objects/Axis.json"),
                    color=(10, 10, 10),
                )
                .translate(0, 0, 0)
                .scale(1.5).setOrigin()
            )
            world = OB.Object_container(objList=(net, axis))
        self._world = world
        gal = Gal_mock(screen=self._dial, resX=size[0], resY=size[1], color=Gal_base.WHITE)
        self._wireframe = DISP.WireFrame(
            gal,
            scale=scale,
            minViewDistance=minViewDistance,
            maxViewDistance=maxViewDistance 
        )

    def reset(self):
        self._world.reset()

    def update(self, x=0, y=0, z=0, yaw=0, pitch=0, roll=0):  #< x:pitvh, y:roll, z:yaw
        """Update the position and attitude angle of 3D world"""
        self._world.reset()
        self._world.rotate(
            x=pitch * PI / 180, y=yaw * PI / 180, z=roll * PI / 180)
        self._world.translate(x=x, y=y, z=z)

    def draw(self, draw=True):
        self._wireframe.gal.clearScreen()
        self._wireframe.draw(self._world)
        super().draw(True)
