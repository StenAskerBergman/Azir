# Apply AFTER exporting a full-bleed research illustration. Never pass frames or controls.
# Usage: pwsh -File tools/fade_research_art.ps1 path/to/rt_riders_page_bg.dds
param([Parameter(Mandatory,Position=0,ValueFromRemainingArguments)][string[]]$Textures)
$ErrorActionPreference = 'Stop'
if (!('ResearchFeather' -as [type])) {
Add-Type -TypeDefinition @"
using System;
public static class ResearchFeather {
    static double[] Axis(int n, double fraction) {
        var a = new double[n];
        for (int i=0; i<n; i++) {
            double t = Math.Min(1, Math.Min(i,n-1-i) / (n*fraction));
            a[i] = t*t*(3-2*t);
        }
        return a;
    }
    // Write only BC3 alpha blocks. Preserve the compressed colour data verbatim.
    static void Block(byte[] data, int p, byte[] alpha) {
        int lo=255, hi=0;
        foreach (byte value in alpha) { lo=Math.Min(lo,value); hi=Math.Max(hi,value); }
        data[p]=(byte)hi; data[p+1]=(byte)lo;
        ulong indices=0;
        if (hi>lo) for(int i=0;i<16;i++) {
            int step=(int)Math.Round(7.0*(hi-alpha[i])/(hi-lo));
            int code=step==0 ? 0 : step==7 ? 1 : step+1;
            indices |= (ulong)code << (3*i);
        }
        for(int i=0;i<6;i++) data[p+2+i]=(byte)(indices>>(8*i));
    }
    public static void Apply(byte[] data, bool scene) {
        int w=BitConverter.ToInt32(data,16), h=BitConverter.ToInt32(data,12);
        bool bc3=BitConverter.ToUInt32(data,84)==0x35545844;
        if (BitConverter.ToUInt32(data,0)!=0x20534444 || BitConverter.ToInt32(data,28)>1 ||
            (bc3 ? data.Length!=128+((w+3)/4)*((h+3)/4)*16 :
            BitConverter.ToUInt32(data,104)!=0xff000000 || data.Length!=128+w*h*4))
            throw new ArgumentException("Expected single-level DXT5 or BGRA8 DDS");
        double width=scene ? .17 : .105;
        var xs=Axis(w,width); var ys=Axis(h,scene ? .19 : .095);
        var a=new byte[16];
        int p=128;
        for(int y=0;y<h;y+=4) for(int x=0;x<w;x+=4) {
            for(int i=0;i<16;i++) {
                int u=Math.Min(w-1,x+i%4), v=Math.Min(h-1,y+i/4);
                a[i]=(byte)Math.Round((scene ? 135 : 255)*xs[u]*ys[v]);
                if(!bc3) data[131+4*(v*w+u)]=a[i];
            }
            if(bc3) { Block(data,p,a); p+=16; }
        }
    }
}
"@
}
foreach ($texture in $Textures) {
    $file = Get-Item -LiteralPath $texture
    $data = [IO.File]::ReadAllBytes($file.FullName)
    # Unique armour was BC1 without alpha. Decode once to lossless BGRA.
    if ([Text.Encoding]::ASCII.GetString($data,84,4) -eq 'DXT1') {
        $temp = Join-Path ([IO.Path]::GetTempPath()) "$([guid]::NewGuid()).dds"
        try {
            magick $file.FullName -alpha on -define dds:compression=none -define dds:mipmaps=0 $temp
            if ($LASTEXITCODE) { throw "Cannot decode $texture" }
            $data = [IO.File]::ReadAllBytes($temp)
        } finally { Remove-Item -LiteralPath $temp -ErrorAction SilentlyContinue }
    }
    # The existing wide campaign scenes use 53% opacity. Tall doctrine strips are opaque.
    $scene = $file.BaseName -match '^rt_scene_(?!doctrine_|strategic_destruction)'
    [ResearchFeather]::Apply($data,$scene)
    [IO.File]::WriteAllBytes($file.FullName,$data)
}
