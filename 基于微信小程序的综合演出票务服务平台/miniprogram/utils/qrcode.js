/**
 * QR Code Generator for WeChat Mini Program
 * Uses qrcode npm package core for standard QR generation
 */
const QRCore = require('./qr-core/index')

function renderQRCode(canvas, text, canvasSize, options = {}) {
  const { bgColor = '#ffffff', fgColor = '#000000', margin = 8 } = options

  const qr = QRCore.create(text, { errorCorrectionLevel: 'M' })
  const modules = qr.modules
  const moduleCount = modules.size
  const dpr = wx.getWindowInfo ? wx.getWindowInfo().pixelRatio : 2

  canvas.width = canvasSize * dpr
  canvas.height = canvasSize * dpr
  const ctx = canvas.getContext('2d')
  ctx.scale(dpr, dpr)

  const cellSize = (canvasSize - margin * 2) / moduleCount

  ctx.fillStyle = bgColor
  ctx.fillRect(0, 0, canvasSize, canvasSize)

  ctx.fillStyle = fgColor
  for (let row = 0; row < moduleCount; row++) {
    for (let col = 0; col < moduleCount; col++) {
      if (modules.data[row * moduleCount + col]) {
        ctx.fillRect(
          margin + col * cellSize,
          margin + row * cellSize,
          Math.ceil(cellSize),
          Math.ceil(cellSize)
        )
      }
    }
  }
}

module.exports = { renderQRCode }
