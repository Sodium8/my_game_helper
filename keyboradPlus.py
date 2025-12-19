import pygame


class keyboard_entering:
    def __init__(self, qsim="q", wsim="w", esim="e", rsim="r", tsim="t", ysim="y", usim="u", isim="i", osim="o",
                 psim="p", asim="a", ssim="s", dsim="d", fsim="f", gsim="g", hsim="h", jsim="j", ksim="k", lsim="l",
                 zsim="z", xsim="x", csim="c", vsim="v", bsim="b", nsim="n", msim="m", TicksForHolding=30,
                 HoldingInterval=2, MaxSimbols=100):
        self.BackSpaceTick = 0
        self.MaxSimbols = MaxSimbols
        self.HoldenBackSpace = False
        self.IsEntering = False
        self.TicksForHolding = TicksForHolding
        self.HoldingIntervalTick = 0
        self.HoldingInterval = HoldingInterval
        self.entered = ""
        self.qsim = qsim
        self.wsim = wsim
        self.esim = esim
        self.rsim = rsim
        self.tsim = tsim
        self.ysim = ysim
        self.usim = usim
        self.isim = isim
        self.osim = osim
        self.psim = psim
        self.asim = asim
        self.ssim = ssim
        self.dsim = dsim
        self.fsim = fsim
        self.gsim = gsim
        self.hsim = hsim
        self.jsim = jsim
        self.ksim = ksim
        self.lsim = lsim
        self.zsim = zsim
        self.xsim = xsim
        self.csim = csim
        self.vsim = vsim
        self.bsim = bsim
        self.nsim = nsim
        self.msim = msim

    def get_text(self):
        return self.entered + "|" if self.IsEntering else self.entered

    def clear(self):
        self.entered = ""

    def event_tick(self, event):
        if event.type == pygame.KEYDOWN:
            if not pygame.key.get_pressed()[pygame.K_LSHIFT]:
                if self.IsEntering and len(self.entered) < self.MaxSimbols:
                    if event.key == pygame.K_q:
                        self.entered += self.qsim
                    if event.key == pygame.K_w:
                        self.entered += self.wsim
                    if event.key == pygame.K_e:
                        self.entered += self.esim
                    if event.key == pygame.K_r:
                        self.entered += self.rsim
                    if event.key == pygame.K_t:
                        self.entered += self.tsim
                    if event.key == pygame.K_y:
                        self.entered += self.ysim
                    if event.key == pygame.K_u:
                        self.entered += self.usim
                    if event.key == pygame.K_i:
                        self.entered += self.isim
                    if event.key == pygame.K_o:
                        self.entered += self.osim
                    if event.key == pygame.K_p:
                        self.entered += self.psim
                    if event.key == pygame.K_a:
                        self.entered += self.asim
                    if event.key == pygame.K_s:
                        self.entered += self.ssim
                    if event.key == pygame.K_d:
                        self.entered += self.dsim
                    if event.key == pygame.K_f:
                        self.entered += self.fsim
                    if event.key == pygame.K_g:
                        self.entered += self.gsim
                    if event.key == pygame.K_h:
                        self.entered += self.hsim
                    if event.key == pygame.K_j:
                        self.entered += self.jsim
                    if event.key == pygame.K_k:
                        self.entered += self.ksim
                    if event.key == pygame.K_l:
                        self.entered += self.lsim
                    if event.key == pygame.K_z:
                        self.entered += self.zsim
                    if event.key == pygame.K_x:
                        self.entered += self.xsim
                    if event.key == pygame.K_c:
                        self.entered += self.csim
                    if event.key == pygame.K_v:
                        self.entered += self.vsim
                    if event.key == pygame.K_b:
                        self.entered += self.bsim
                    if event.key == pygame.K_n:
                        self.entered += self.nsim
                    if event.key == pygame.K_m:
                        self.entered += self.msim
                    if event.key == pygame.K_1:
                        self.entered += "1"
                    if event.key == pygame.K_2:
                        self.entered += "2"
                    if event.key == pygame.K_3:
                        self.entered += "3"
                    if event.key == pygame.K_4:
                        self.entered += "4"
                    if event.key == pygame.K_5:
                        self.entered += "5"
                    if event.key == pygame.K_6:
                        self.entered += "6"
                    if event.key == pygame.K_7:
                        self.entered += "7"
                    if event.key == pygame.K_8:
                        self.entered += "8"
                    if event.key == pygame.K_9:
                        self.entered += "9"
                    if event.key == pygame.K_0:
                        self.entered += "0"
                    if event.key == pygame.K_SLASH:
                        self.entered += "/"
                    if event.key == pygame.K_SEMICOLON:
                        self.entered += ";"
            else:
                if self.IsEntering and len(self.entered) < self.MaxSimbols:
                    if event.key == pygame.K_q:
                        self.entered += self.qsim.upper()
                    if event.key == pygame.K_w:
                        self.entered += self.wsim.upper()
                    if event.key == pygame.K_e:
                        self.entered += self.esim.upper()
                    if event.key == pygame.K_r:
                        self.entered += self.rsim.upper()
                    if event.key == pygame.K_t:
                        self.entered += self.tsim.upper()
                    if event.key == pygame.K_y:
                        self.entered += self.ysim.upper()
                    if event.key == pygame.K_u:
                        self.entered += self.usim.upper()
                    if event.key == pygame.K_i:
                        self.entered += self.isim.upper()
                    if event.key == pygame.K_o:
                        self.entered += self.osim.upper()
                    if event.key == pygame.K_p:
                        self.entered += self.psim.upper()
                    if event.key == pygame.K_a:
                        self.entered += self.asim.upper()
                    if event.key == pygame.K_s:
                        self.entered += self.ssim.upper()
                    if event.key == pygame.K_d:
                        self.entered += self.dsim.upper()
                    if event.key == pygame.K_f:
                        self.entered += self.fsim.upper()
                    if event.key == pygame.K_g:
                        self.entered += self.gsim.upper()
                    if event.key == pygame.K_h:
                        self.entered += self.hsim.upper()
                    if event.key == pygame.K_j:
                        self.entered += self.jsim.upper()
                    if event.key == pygame.K_k:
                        self.entered += self.ksim.upper()
                    if event.key == pygame.K_l:
                        self.entered += self.lsim.upper()
                    if event.key == pygame.K_z:
                        self.entered += self.zsim.upper()
                    if event.key == pygame.K_x:
                        self.entered += self.xsim.upper()
                    if event.key == pygame.K_c:
                        self.entered += self.csim.upper()
                    if event.key == pygame.K_v:
                        self.entered += self.vsim.upper()
                    if event.key == pygame.K_b:
                        self.entered += self.bsim.upper()
                    if event.key == pygame.K_n:
                        self.entered += self.nsim.upper()
                    if event.key == pygame.K_m:
                        self.entered += self.msim.upper()
                    if event.key == pygame.K_1:
                        self.entered += "!"
                    if event.key == pygame.K_2:
                        self.entered += "@"
                    if event.key == pygame.K_3:
                        self.entered += "#"
                    if event.key == pygame.K_4:
                        self.entered += "$"
                    if event.key == pygame.K_5:
                        self.entered += "%"
                    if event.key == pygame.K_6:
                        self.entered += "^"
                    if event.key == pygame.K_7:
                        self.entered += "&"
                    if event.key == pygame.K_8:
                        self.entered += "*"
                    if event.key == pygame.K_9:
                        self.entered += "("
                    if event.key == pygame.K_0:
                        self.entered += ")"
                    if event.key == pygame.K_SLASH:
                        self.entered += "?"
                    if event.key == pygame.K_SEMICOLON:
                        self.entered += ":"
            if self.IsEntering and len(self.entered) < self.MaxSimbols:
                if event.key == pygame.K_SPACE:
                    self.entered += " "
                if event.key == pygame.K_COMMA:
                    self.entered += ","
                if event.key == pygame.K_PERIOD:
                    self.entered += "."
            if event.key == pygame.K_BACKSPACE:
                if self.IsEntering:
                    self.HoldenBackSpace = True
                    self.entered = self.entered[0:-1]
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_BACKSPACE:
                self.HoldenBackSpace = False

    def tick(self):
        if self.HoldenBackSpace:
            self.BackSpaceTick += 1
            if self.BackSpaceTick >= self.TicksForHolding:
                self.HoldingIntervalTick += 1
                if self.HoldingIntervalTick >= self.HoldingInterval:
                    self.entered = self.entered[0:-1]
                    self.HoldingIntervalTick = 0
        else:
            self.HoldingIntervalTick = 0
            self.BackSpaceTick = 0


def tapped_on(pos, Haborits):
    return Haborits[0] <= pos[0] <= Haborits[0] + Haborits[2] and Haborits[1] <= pos[1] <= Haborits[1] + Haborits[3]


class TextSpace:
    def __init__(self, Haborits, MaxSimbols, TicksForHolding=10, HoldingInterval=5, qsim="q", wsim="w", esim="e",
                 rsim="r", tsim="t", ysim="y", usim="u", isim="i", osim="o",
                 psim="p", asim="a", ssim="s", dsim="d", fsim="f", gsim="g", hsim="h", jsim="j", ksim="k", lsim="l",
                 zsim="z", xsim="x", csim="c", vsim="v", bsim="b", nsim="n", msim="m"):
        self.KeyChecker = keyboard_entering(TicksForHolding=TicksForHolding,
                                            HoldingInterval=HoldingInterval, MaxSimbols=MaxSimbols,
                                            qsim=qsim, wsim=wsim, esim=esim, rsim=rsim, tsim=tsim, ysim=ysim, usim=usim,
                                            isim=isim, osim=osim,
                                            psim=psim, asim=asim, ssim=ssim, dsim=dsim, fsim=fsim, gsim=gsim, hsim=hsim,
                                            jsim=jsim, ksim=ksim,
                                            lsim=lsim, zsim=zsim, xsim=xsim, csim=csim, vsim=vsim, bsim=bsim, nsim=nsim,
                                            msim=msim)
        self.do_draw = True
        self.works = True
        self.Haborits = Haborits

    def draw(self, surface, font, TextColor, FrameColor):
        if self.do_draw:
            pygame.draw.rect(surface, FrameColor, self.Haborits)
            text = font.render(self.KeyChecker.get_text(), True, TextColor)
            surface.blit(text, (self.Haborits[0], self.Haborits[1]))

    def event_tick(self, event):
        self.KeyChecker.event_tick(event)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.works:
                    self.KeyChecker.IsEntering = tapped_on(pygame.mouse.get_pos(), self.Haborits)

    def tick(self):
        self.KeyChecker.tick()
