#version 330
in vec2 fragTexCoord;
in vec4 fragColor;

out vec4 finalColor;

uniform sampler2D texture0;
uniform vec2 size;
uniform vec4 color;
uniform float thickness;
uniform vec4 radii;

float calculate_dist(vec2 p, vec2 b, vec4 r){
    vec2 s = step(0.0, p);

    float current_radius = mix(
        mix(r.w, r.z, s.x),
        mix(r.x, r.y, s.x),
        s.y
    );

    vec2 q = abs(p) - b + current_radius;
    return min(max(q.x, q.y), 0.0) + length(max(q, 0.0)) - current_radius;
}

void main(){
    vec2 half_size = size * 0.5;
    vec2 pos = fragTexCoord * size - half_size;
    float dist = calculate_dist(pos, half_size, radii);
    float anti_aliasing = max(fwidth(dist), 1e-4) * 0.707;
    float alpha = smoothstep(-anti_aliasing, anti_aliasing, -dist);
    float border_mix = smoothstep(-thickness - anti_aliasing, -thickness + anti_aliasing, dist);
    vec4 texture_color = texture(texture0, fragTexCoord) * fragColor;
    texture_color.rgb *= texture_color.a;
    vec4 premultiplied_border = vec4(color.rgb * color.a, color.a);
    finalColor = mix(texture_color, premultiplied_border, border_mix) * alpha;
}
